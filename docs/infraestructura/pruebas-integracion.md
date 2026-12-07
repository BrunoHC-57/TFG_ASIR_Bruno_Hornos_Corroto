# Pruebas finales de integración de SmartFactory

## 1. Objetivo

Validar el funcionamiento conjunto de los servicios que componen la infraestructura SmartFactory y comprobar la correcta transmisión, almacenamiento y visualización de la telemetría industrial.

Fecha de las pruebas: 07/12/2026.

## 2. Validación de los contenedores Docker

Se ha comprobado el estado de los servicios mediante el comando `sudo docker ps`.

Los cinco contenedores se encontraban activos:

- smartfactory-mqtt
- smartfactory-influxdb
- smartfactory-grafana
- smartfactory-receptor
- smartfactory-simulador

Resultado: satisfactorio.

## 3. Comunicación MQTT

Se ha comprobado la recepción de telemetría correspondiente a las máquinas Cinta_1 y Cinta_2 mediante los registros del receptor Python.

La visualización de datos recientes en Grafana confirma el funcionamiento de la cadena de comunicación y almacenamiento.

Resultado: satisfactorio.

## 4. Almacenamiento y visualización

Se ha accedido al dashboard de SmartFactory desde la máquina de administración mediante la dirección http://192.168.20.10:3000.

Se ha comprobado la visualización de datos correspondientes a los últimos cinco minutos.

Resultado: satisfactorio.

## 5. Persistencia de datos

Se ha seleccionado un intervalo de visualización de las últimas 24 horas en Grafana.

Se han recuperado registros anteriores al último reinicio del servidor, confirmando la persistencia de los datos históricos disponibles.

Resultado: satisfactorio.

## 6. Estados de funcionamiento

Se han identificado los siguientes estados de las máquinas simuladas:

- Funcionando.
- WARNING.
- ERROR.

También se ha observado una velocidad de 0 m/s asociada al estado de error, representando la parada de las máquinas.

Resultado: satisfactorio.

## 7. Validación de alertas

Se ha comprobado la regla de temperatura crítica configurada en Grafana.

La condición de activación establece un umbral superior a 80 °C, con un intervalo de evaluación de un minuto.

| Máquina | Temperatura | Estado de alerta |
|---|---|---|
| Cinta_1 | 80,3 °C | Firing |
| Cinta_2 | 81,1 °C | Firing |

Ambas alertas se han activado correctamente al superar el umbral establecido.

Resultado: satisfactorio.

## 8. Resumen de resultados

| Prueba | Resultado |
|---|---|
| Disponibilidad de contenedores | Correcto |
| Generación de telemetría | Correcto |
| Comunicación MQTT | Correcto |
| Recepción de datos | Correcto |
| Almacenamiento en InfluxDB | Correcto |
| Visualización en Grafana | Correcto |
| Persistencia de datos históricos | Correcto |
| Detección de anomalías | Correcto |
| Activación de alertas | Correcto |

## 9. Limitaciones

- No se ha validado el envío de notificaciones externas.
- La comunicación MQTT utiliza autenticación, pero no cifrado TLS.
- La estabilidad del servidor a largo plazo requiere seguimiento adicional.
- La persistencia observada no garantiza la ausencia de pérdidas puntuales de datos.

## 10. Conclusiones

Las pruebas realizadas permiten validar el funcionamiento integrado de la infraestructura SmartFactory.

El sistema permite simular maquinaria industrial, transmitir telemetría mediante MQTT, almacenar datos en InfluxDB, visualizar métricas mediante Grafana y detectar automáticamente condiciones anómalas.

Los resultados obtenidos demuestran la viabilidad de la infraestructura desarrollada como plataforma de monitorización industrial.
## Pruebas de la aplicacion web

Fecha: 07/12/2026.

| Prueba | Resultado |
|---|---|
| Construccion del contenedor web | Correcto |
| Ejecucion de seis contenedores | Correcto |
| Respuesta HTTP local | 200 OK |
| Acceso desde VM-ADMIN | Correcto |
| Visualizacion de dos maquinas | Correcto |
| Deteccion de sobrecalentamiento | Correcto |
| Reinicio remoto mediante MQTT | Correcto |
| Actualizacion del estado web | Correcto |
| Recuperacion de temperatura y velocidad en Grafana | Correcto |
| Bloqueo del puerto 5000 desde produccion | Pendiente de prueba directa |

Las pruebas permiten verificar el ciclo de deteccion de averias y recuperacion remota de la maquinaria simulada.
