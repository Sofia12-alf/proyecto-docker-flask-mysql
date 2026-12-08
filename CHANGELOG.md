\# CHANGELOG



Todos los cambios importantes de este proyecto se documentan en este archivo.



El proyecto utiliza versionado semántico (MAJOR.MINOR.PATCH).



\## \[1.0.0] - 2026-12-08



\### Añadido

\- Aplicación web desarrollada con Flask y base de datos MySQL mediante Docker.

\- Configuración de servicios y redes con Docker Compose.

\- Pruebas automatizadas con pytest.

\- Pipeline de integración continua con Jenkins.

\- Pipeline de integración continua con GitHub Actions.

\- Pipeline de integración continua con CircleCI.

\- Construcción automatizada de imágenes Docker para la aplicación y la base de datos.

\- Prueba de integración entre Flask y MySQL en Jenkins.



\### Corregido

\- Codificación del archivo Jenkinsfile para permitir su ejecución.

\- Configuración de Jenkins para eliminar una opción no disponible.

\- Tiempo de espera y reintentos de pip durante la instalación de dependencias Docker.



\### Infraestructura

\- Configuración de Jenkins LTS en Docker con Jenkins Configuration as Code (JCasC).

\- Configuración de trabajos de CI para ejecutar pruebas y construir imágenes.

\- Ejecución de los pipelines sobre la rama main.

