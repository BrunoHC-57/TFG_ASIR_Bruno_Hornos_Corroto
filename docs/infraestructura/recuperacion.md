# Copias de seguridad y recuperación ante desastres

## 1. Objetivo

Garantizar la capacidad de recuperación de los servicios y datos de SmartFactory ante posibles fallos del sistema, pérdidas de información o errores de configuración.

## 2. Estrategia de copias de seguridad

La estrategia de protección contempla los siguientes elementos:

- Datos históricos de InfluxDB.
- Configuración de InfluxDB.
- Datos y configuración de Grafana.
- Dashboard de monitorización industrial.
- Reglas de alertas.
- Configuración del firewall OPNsense.
- Código fuente y documentación del proyecto.

Las copias de seguridad se almacenan fuera del repositorio Git para evitar la exposición de información sensible.

## 3. Copias de seguridad de InfluxDB

Se han realizado copias de seguridad de los volúmenes persistentes de Docker asociados a InfluxDB.

Los archivos generados son:

- influxdb_data.tar.gz
- influxdb_config.tar.gz

Se ha comprobado la integridad de los archivos comprimidos antes de realizar las pruebas de recuperación.

## 4. Prueba de restauración de InfluxDB

Se ha realizado una prueba de recuperación utilizando volúmenes independientes de Docker.

El procedimiento ha consistido en:

1. Realizar una copia preventiva de los datos existentes.
2. Crear nuevos volúmenes de Docker.
3. Restaurar los archivos de respaldo.
4. Iniciar una instancia de InfluxDB utilizando los volúmenes restaurados.
5. Comprobar el acceso y los permisos de escritura.
6. Verificar el funcionamiento de los servicios.

La prueba permitió comprobar la viabilidad del procedimiento de recuperación sin eliminar los volúmenes originales.

## 5. Copias de seguridad de Grafana

Se ha realizado una copia del volumen persistente de Grafana mediante el archivo:

- grafana_data.tar.gz

Adicionalmente, se han exportado las configuraciones en formato JSON:

- grafana/smartfactory-monitorizacion.json
- grafana/alertas/temperatura-critica.json

Estas exportaciones facilitan la recuperación del dashboard y de la configuración de alertas.

## 6. Copia de seguridad de OPNsense

Se ha exportado una copia cifrada de la configuración del firewall OPNsense en formato XML.

La copia contiene la configuración de red y las reglas de seguridad de la infraestructura.

Se ha generado una suma de comprobación SHA256 para verificar la integridad del archivo.

La copia se ha almacenado tanto en la máquina de administración como en el equipo anfitrión Windows.

## 7. Recuperación tras el reinicio del servidor

Se ha realizado un apagado controlado de VM-SERVICIOS y un posterior arranque de los servicios.

Después del reinicio se ha comprobado:

- Disponibilidad de los cinco contenedores Docker.
- Recepción de telemetría mediante MQTT.
- Almacenamiento de nuevos datos.
- Acceso al dashboard de Grafana.
- Disponibilidad de registros anteriores al reinicio.
- Funcionamiento de las alertas de temperatura.

Los resultados obtenidos han sido satisfactorios.

## 8. Protección de información sensible

Los archivos de respaldo y las credenciales se mantienen fuera del control de versiones mediante la configuración de .gitignore.

El repositorio GitHub contiene el código fuente, las configuraciones no sensibles y la documentación necesaria para facilitar la reconstrucción de la infraestructura.

## 9. Resultados de las pruebas

| Prueba | Resultado |
|---|---|
| Backup de InfluxDB | Correcto |
| Integridad de archivos comprimidos | Correcto |
| Restauración de InfluxDB | Probada |
| Backup de Grafana | Correcto |
| Exportación del dashboard | Correcto |
| Exportación de alertas | Correcto |
| Backup cifrado de OPNsense | Correcto |
| Verificación SHA256 | Correcto |
| Persistencia tras reinicio | Correcto |
| Restauración completa de OPNsense | No realizada |
| Recuperación integral desde cero | No validada |

## 10. Limitaciones y mejoras futuras

- Automatización periódica de las copias de seguridad.
- Establecimiento de políticas de retención.
- Almacenamiento de copias en una ubicación externa adicional.
- Validación completa de la restauración de OPNsense.
- Pruebas periódicas de recuperación ante desastres.
- Definición y medición de objetivos RPO y RTO.
- Seguimiento de la estabilidad del servidor.

## 11. Conclusiones

SmartFactory dispone de mecanismos de respaldo que permiten proteger sus datos históricos y configuraciones principales.

Las pruebas realizadas demuestran la viabilidad de la recuperación de InfluxDB y la persistencia de los datos tras el reinicio del servidor.

La estrategia implementada constituye una base para mejorar la continuidad del servicio y reducir el impacto de posibles fallos de la infraestructura.
## Actualizacion de la copia de OPNsense

Fecha: 07/12/2026.

Tras incorporar la regla de acceso a SmartFactory Web se exporta una nueva configuracion cifrada del firewall.

Archivo: config-OPNsense.internal-20261207194205.xml

Se conserva junto a la copia anterior en VM-ADMIN. Ambas copias superan la comprobacion SHA256.

La nueva copia no se ha transferido a Windows debido a la retirada de la carpeta compartida. No se ha realizado una prueba de restauracion.
