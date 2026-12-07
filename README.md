# SmartFactory — Monitorización industrial

## Proyecto de Fin de Grado — ASIR

**Autor:** Bruno Hornos Corroto.

## 1. Descripción del proyecto

SmartFactory es una infraestructura de monitorización industrial que permite simular maquinaria, transmitir telemetría, almacenar datos históricos, visualizar métricas y detectar automáticamente anomalías de funcionamiento.

El proyecto integra tecnologías de sistemas, redes, virtualización, contenedores, seguridad informática e Internet de las Cosas (IoT).

## 2. Objetivos

- Simular el funcionamiento de maquinaria industrial.
- Transmitir telemetría mediante MQTT.
- Almacenar datos históricos.
- Monitorizar las máquinas mediante dashboards.
- Detectar automáticamente temperaturas críticas.
- Implementar una infraestructura virtualizada y segmentada.
- Proteger los servicios mediante autenticación y reglas de firewall.
- Implementar mecanismos de respaldo y recuperación.

## 3. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python | Simulación y recepción de telemetría |
| MQTT | Protocolo de comunicación |
| Eclipse Mosquitto | Broker MQTT |
| InfluxDB | Base de datos de series temporales |
| Grafana | Monitorización y alertas |
| Docker | Contenedores |
| Docker Compose | Orquestación de servicios |
| Ubuntu | Sistema operativo |
| VirtualBox | Virtualización |
| OPNsense | Firewall y segmentación de redes |
| SSH | Administración remota |
| Git y GitHub | Control de versiones |
| Visual Studio Code | Entorno de desarrollo |

## 4. Arquitectura funcional

**Simulador Python → MQTT → Receptor Python → InfluxDB → Grafana**

La infraestructura permite monitorizar dos cintas transportadoras simuladas y detectar condiciones anómalas mediante alertas de temperatura.

## 5. Arquitectura de red

| Red | Direccionamiento |
|---|---|
| Administración | 192.168.10.0/24 |
| Servicios | 192.168.20.0/24 |
| Producción | 192.168.30.0/24 |

La comunicación entre las redes está controlada mediante OPNsense.

## 6. Servicios

| Servicio | Puerto |
|---|---|
| Mosquitto | 1883 |
| InfluxDB | 8086 |
| Grafana | 3000 |
| SSH | 22 |

El acceso a los servicios está condicionado por las reglas del firewall.

## 7. Despliegue

El proyecto utiliza Docker Compose para definir los servicios.

Antes del despliegue es necesario configurar las variables de entorno, las credenciales de MQTT, los parámetros de InfluxDB y los volúmenes persistentes requeridos por compose.yaml.

Una vez preparada la configuración, los servicios pueden iniciarse mediante:

`docker compose up -d`

Para comprobar su estado:

`docker ps`

El dashboard de monitorización se encuentra disponible en la infraestructura desplegada mediante:

http://192.168.20.10:3000

## 8. Documentación técnica

- docs/infraestructura/arquitectura-red.md
- docs/infraestructura/opnsense.md
- docs/infraestructura/pruebas-integracion.md
- docs/infraestructura/recuperacion.md

## 9. Seguridad

La infraestructura incorpora:

- Segmentación de redes.
- Firewall OPNsense.
- Autenticación MQTT.
- Administración remota mediante SSH.
- Exclusión de credenciales del repositorio.
- Copias de seguridad de datos y configuraciones.

## 10. Resultados

Se ha validado el funcionamiento integrado de los servicios, la recepción de telemetría, la persistencia de datos históricos y la activación automática de alertas cuando las temperaturas superan los 80 °C.

También se han realizado pruebas de recuperación de InfluxDB y comprobaciones de seguridad entre las redes.

## 11. Limitaciones y líneas futuras

- Desarrollo de una aplicación web propia.
- Gestión automatizada de incidencias.
- Gestión de mantenimiento preventivo.
- Inventario de repuestos.
- Ampliación del número de máquinas simuladas.
- Implementación de TLS en MQTT.
- Notificaciones externas de alertas.
- Automatización de copias de seguridad.
- Validación integral de recuperación ante desastres.
- Seguimiento de la estabilidad del servidor.

## 12. Estado del proyecto

Infraestructura de monitorización industrial implementada y validada mediante pruebas funcionales.

Proyecto desarrollado con fines académicos para el ciclo de Administración de Sistemas Informáticos en Red (ASIR).
## Aplicacion web y control remoto

SmartFactory incorpora una aplicacion web propia desarrollada con Flask y desplegada mediante Docker.

- Visualizacion del estado de las maquinas.
- Deteccion automatica de incidencias.
- Visualizacion de temperatura, velocidad y horas de funcionamiento.
- Reinicio individual de las maquinas simuladas mediante MQTT.
- Actualizacion de la telemetria tras la recuperacion.
- Integracion con InfluxDB y Grafana.

Acceso desde VM-ADMIN:
http://192.168.20.10:5000

El sistema dispone de seis contenedores Docker.

La aplicacion no incluye inventario de repuestos, autenticacion propia, HTTPS ni historial persistente de incidencias.
