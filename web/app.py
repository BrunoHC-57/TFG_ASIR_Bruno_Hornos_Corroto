import os
import json
import time
from threading import Lock
from flask import Flask, render_template_string, redirect, abort
import paho.mqtt.client as mqtt

app = Flask(__name__)
maquinas = {}
pendientes = {}
lock = Lock()
identificadores = ["cinta1", "cinta2"]

def conectar(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe("smartfactory/+/telemetria")

def recibir(client, userdata, msg):
    try:
        identificador = msg.topic.split("/")[1]
        if identificador not in identificadores:
            return
        datos = json.loads(msg.payload.decode())
        datos["ultima_actualizacion"] = time.time()
        with lock:
            maquinas[identificador] = datos
            if datos["Estado"] == "Funcionando":
                pendientes.pop(identificador, None)
    except (ValueError, KeyError, IndexError):
        pass

cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
cliente.username_pw_set(
    os.getenv("MQTT_USUARIO"),
    os.getenv("MQTT_PASSWORD")
)
cliente.on_connect = conectar
cliente.on_message = recibir
cliente.connect_async(os.getenv("MQTT_HOST", "mosquitto"), 1883, 60)
cliente.loop_start()

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="5">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SmartFactory</title>
<style>
* { box-sizing: border-box; }
body {
    background: #0f172a;
    color: #e2e8f0;
    font-family: Arial, sans-serif;
    margin: 0;
}
header {
    background: #1e293b;
    padding: 25px 6%;
    border-bottom: 3px solid #38bdf8;
}
h1 { margin: 0; color: #38bdf8; }
main { max-width: 1100px; margin: auto; padding: 25px; }
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
}
.card {
    background: #1e293b;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 20px;
}
.numero { font-size: 36px; font-weight: bold; }
.ok { color: #4ade80; }
.error { color: #f87171; }
.warning { color: #fbbf24; }
button {
    background: #2563eb;
    color: white;
    padding: 14px;
    border: 0;
    border-radius: 8px;
    cursor: pointer;
    width: 100%;
    font-size: 16px;
}
button:hover { background: #1d4ed8; }
button:disabled { background: #475569; cursor: default; }
a { color: #38bdf8; }
footer { text-align: center; color: #94a3b8; padding: 25px; }
</style>
</head>
<body>
<header>
<h1>SmartFactory</h1>
<p>Monitorizacion industrial y control remoto</p>
</header>
<main>
<div class="grid">
<div class="card">
Maquinas conectadas
<p class="numero">{{ conectadas }}</p>
</div>
<div class="card">
Maquinas operativas
<p class="numero ok">{{ operativas }}</p>
</div>
<div class="card">
Incidencias activas
<p class="numero error">{{ incidencias }}</p>
</div>
</div>
<h2>Control de maquinaria</h2>
<div class="grid">
{% for id, m in maquinas.items() %}
<div class="card">
<h2>{{ m.Nombre }}</h2>
{% if m.desconectada %}
<h3 class="warning">Sin telemetria reciente</h3>
{% elif m.Estado == "ERROR" %}
<h3 class="error">INCIDENCIA ACTIVA</h3>
<p>Motivo: sobrecalentamiento</p>
{% elif m.Estado == "WARNING" %}
<h3 class="warning">Advertencia de temperatura</h3>
{% else %}
<h3 class="ok">Funcionando correctamente</h3>
{% endif %}
<p>Temperatura: {{ m.Temperatura }} &deg;C</p>
<p>Velocidad: {{ m.Velocidad }} m/s</p>
<p>Horas: {{ m.Horas }}</p>
<p>Produccion: {{ m.Produccion }}</p>
{% if m.desconectada %}
<button disabled>Sin conexion</button>
{% elif m.pendiente %}
<button disabled>Esperando confirmacion MQTT...</button>
{% elif m.Estado == "ERROR" %}
<form method="POST" action="/reiniciar/{{ id }}">
<button type="submit">Reiniciar maquina</button>
</form>
{% else %}
<button disabled>Maquina operativa</button>
{% endif %}
</div>
{% endfor %}
</div>
{% if not maquinas %}
<p>Esperando telemetria de las maquinas...</p>
{% endif %}
<p><a href="http://192.168.20.10:3000">Abrir monitorizacion en Grafana</a></p>
</main>
<footer>SmartFactory | TFG ASIR | Bruno Hornos Corroto</footer>
</body>
</html>
"""

@app.get("/")
def inicio():
    ahora = time.time()
    with lock:
        datos = {
            k: dict(v, desconectada=ahora-v["ultima_actualizacion"]>20,
                    pendiente=ahora-pendientes.get(k, 0)<15)
            for k, v in maquinas.items()
        }
    conectadas = sum(not m["desconectada"] for m in datos.values())
    operativas = sum(m["Estado"] != "ERROR" and not m["desconectada"] for m in datos.values())
    incidencias = sum(m["Estado"] == "ERROR" and not m["desconectada"] for m in datos.values())
    return render_template_string(
        HTML, maquinas=datos, conectadas=conectadas,
        operativas=operativas, incidencias=incidencias
    )

@app.post("/reiniciar/<identificador>")
def reiniciar(identificador):
    with lock:
        m = maquinas.get(identificador)
        if not m or identificador not in identificadores:
            abort(404)
        if m["Estado"] != "ERROR" or time.time()-m["ultima_actualizacion"]>20:
            abort(409)
        if time.time()-pendientes.get(identificador, 0)<15:
            return redirect("/")
        if not cliente.is_connected():
            abort(503)
        resultado = cliente.publish(
            f"smartfactory/{identificador}/comandos",
            "RESET", qos=1, retain=False
        )
        if resultado.rc != mqtt.MQTT_ERR_SUCCESS:
            abort(503)
        pendientes[identificador] = time.time()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
