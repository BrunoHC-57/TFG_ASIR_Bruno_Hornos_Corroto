# Seguridad y segmentación de redes con OPNsense

## 1. Objetivo

La implementación de OPNsense en el proyecto SmartFactory tiene como objetivo proteger la infraestructura industrial mediante la segmentación de redes, el control del tráfico y la aplicación de políticas de acceso diferenciadas.

Se pretende garantizar que los dispositivos de producción puedan transmitir información al servidor de monitorización sin disponer de acceso directo a los servicios administrativos.

## 2. Segmentación de redes

La infraestructura se divide en tres redes independientes:

| Red | Subred | Puerta de enlace | Función |
|---|---|---|---|
| Administración | 192.168.10.0/24 | 192.168.10.1 | Gestión de la infraestructura |
| Servicios | 192.168.20.0/24 | 192.168.20.1 | Alojamiento de servicios SmartFactory |
| Producción | 192.168.30.0/24 | 192.168.30.1 | Comunicación industrial mediante MQTT |

OPNsense actúa como firewall y router entre las diferentes redes internas de VirtualBox.

### Equipos principales

- VM-FIREWALL: gestión del tráfico y aplicación de políticas de seguridad.
- VM-ADMIN: administración de la infraestructura, con dirección IP 192.168.10.10.
- VM-SERVICIOS: alojamiento de los servicios Docker, con dirección IP 192.168.20.10.

## 3. Políticas de seguridad del firewall

Las reglas de OPNsense se han configurado siguiendo el principio de mínimo privilegio, restringiendo las comunicaciones entre las diferentes redes según las necesidades del proyecto.

### Red de Administración

Se permite el acceso administrativo a los siguientes servicios:

- Grafana: TCP 3000.
- InfluxDB: TCP 8086.
- SSH: TCP 22.

### Red de Producción

Se permite la comunicación con el servidor MQTT mediante el puerto TCP 1883.

Se restringe el acceso a Grafana, InfluxDB y SSH.

La regla MQTT operativa utiliza los siguientes parámetros:

- Interfaz: OPT2.
- Acción: Pass.
- Dirección: In.
- Versión: IPv4.
- Protocolo: TCP.
- Origen: 192.168.30.0/24.
- Destino: 192.168.20.10/32.
- Puerto de destino: 1883.
- Registro de eventos: habilitado.

## 4. Seguridad del protocolo MQTT

El broker Eclipse Mosquitto dispone de autenticación mediante usuario y contraseña.

Las pruebas realizadas han permitido comprobar:

- Rechazo de conexiones sin credenciales válidas.
- Autenticación correcta de clientes autorizados.
- Publicación de mensajes MQTT.
- Suscripción a temas MQTT.
- Recepción efectiva de mensajes con QoS 1.

Las credenciales se almacenan en archivos privados excluidos del repositorio Git mediante el archivo .gitignore.

## 5. Pruebas de conectividad y seguridad

Fecha de validación: 7 de diciembre de 2026.

Para realizar las pruebas desde Producción, se conectó temporalmente VM-ADMIN a dicha red utilizando la dirección IP 192.168.30.10/24.

Se utilizó Netcat para comprobar la conectividad TCP con los servicios.

### Resultados obtenidos

| Servicio | Puerto | Producción | Administración |
|---|---|---|---|
| MQTT | 1883 | Permitido | No probado |
| Grafana | 3000 | Bloqueado | Permitido |
| InfluxDB | 8086 | Bloqueado | Permitido |
| SSH | 22 | Bloqueado | Permitido |

### Validación de MQTT

Se utilizaron las herramientas mosquitto_pub y mosquitto_sub para comprobar el funcionamiento del protocolo MQTT desde la red de Producción.

Tema utilizado: smartfactory/prueba.

Mensaje de prueba: SmartFactory_OK.

Los resultados obtenidos fueron:

- CONNACK (0): conexión autenticada correctamente.
- SUBACK: suscripción aceptada.
- PUBACK: publicación confirmada.
- Recepción correcta del mensaje SmartFactory_OK.

La prueba demuestra que un cliente autorizado de Producción puede publicar y recibir mensajes a través del broker MQTT sin disponer de acceso a los servicios administrativos comprobados.

### Restauración de VM-ADMIN

Tras finalizar las pruebas, VM-ADMIN fue devuelta a su red original de Administración.

Se verificó la recuperación de su dirección IP, puerta de enlace y conectividad con OPNsense, obteniendo un 0 % de pérdida de paquetes en la prueba ICMP.

También se comprobó satisfactoriamente el acceso TCP a Grafana, InfluxDB y SSH.

## 6. Copia de seguridad de OPNsense

Se realizó una copia de seguridad de la configuración del firewall desde la interfaz web de OPNsense.

Ruta de navegación:

System > Configuration > Backups.

La configuración se exportó en formato XML cifrado mediante contraseña.

### Almacenamiento de las copias

Copia local en VM-ADMIN:

    ~/backups-smartfactory/opnsense/

Copia externa en el equipo anfitrión Windows:

    C:\SF-Transferencia\OPNsense\

### Verificación de integridad

Se generó una suma de comprobación SHA-256 mediante el siguiente comando:

    sha256sum *.xml > SHA256SUMS.txt

Posteriormente, se verificó la integridad del archivo:

    sha256sum -c SHA256SUMS.txt

La comprobación devolvió el resultado OK tanto en la ubicación original como en la carpeta compartida con Windows.

El archivo de configuración y su contraseña se mantienen fuera del repositorio público del proyecto.

## 7. Incidencias y resolución

Durante la implementación se detectó una incidencia en la regla de acceso MQTT desde Producción.

Se realizaron tareas de diagnóstico mediante:

- Inspección de reglas activas con pfctl.
- Comprobación de alias de red y destino.
- Captura de tráfico mediante tcpdump.
- Revisión de registros del firewall.
- Pruebas de conectividad mediante Netcat.
- Revisión de registros del contenedor Mosquitto.

La incidencia se resolvió mediante una regla que utiliza directamente la subred de origen, la dirección IP del servidor y el puerto MQTT.

La regla anterior basada en alias quedó deshabilitada.

Posteriormente, se verificó el funcionamiento de la comunicación MQTT y el mantenimiento de las restricciones de acceso a los servicios administrativos.

## 8. Limitaciones y futuras mejoras

Aunque las pruebas realizadas han sido satisfactorias, se identifican las siguientes posibilidades de mejora:

- Implementación de TLS para cifrar las comunicaciones MQTT.
- Revisión y recuperación del uso de alias en las reglas del firewall.
- Automatización de las copias de seguridad.
- Prueba de restauración de la configuración de OPNsense en un entorno controlado.
- Revisión periódica de las credenciales y políticas de acceso.

La comprobación SHA-256 garantiza la coincidencia del archivo con la suma generada, pero no sustituye una prueba de restauración.

## 9. Conclusiones

La implementación de OPNsense ha permitido establecer una infraestructura segmentada con políticas de acceso diferenciadas entre las redes de Administración, Servicios y Producción.

Las pruebas realizadas demuestran que los dispositivos de Producción pueden comunicarse mediante MQTT autenticado, mientras que los servicios administrativos comprobados permanecen inaccesibles desde dicha red.

La incorporación de copias de seguridad cifradas, verificaciones de integridad y mecanismos de autenticación mejora la seguridad y la capacidad de recuperación de SmartFactory.

## Ampliacion: acceso a SmartFactory Web

Se incorpora una regla en LAN para permitir conexiones TCP desde el alias VM_ADMIN hacia 192.168.20.10 por el puerto 5000.

La regla se situa antes del bloqueo general hacia la red de servicios.

Se ha comprobado el acceso desde VM-ADMIN.

La revision visual de las reglas de produccion no muestra autorizaciones para el puerto 5000. No se ha realizado una prueba directa de bloqueo desde dicha red.
