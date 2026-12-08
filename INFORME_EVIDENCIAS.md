# Informe de evidencias – Proyecto Docker

Fecha: 8 de diciembre de 2026

Integrante: 1 estudiante

Repositorio: https://github.com/Sofia12-alf/proyecto-docker-flask-mysql.git

Rama principal: main

Versión: v1.0.0

## 1\. Objetivo

Implementar una aplicación web utilizando Flask y MySQL, contenerizar sus servicios mediante Docker y configurar procesos de integración continua (CI) utilizando Jenkins, GitHub Actions y CircleCI.


## 2\. Arquitectura

Usuario/navegador → `app` (Flask, puerto 5000) → red `red-proyecto` → `db` (MySQL, puerto interno 3306) → volumen `datos\_mysql`.



El proyecto está compuesto por los siguientes elementos:



Aplicación: desarrollada en Python utilizando Flask.



Base de datos: MySQL 8.4.5.



Contenedores: Docker para empaquetar y ejecutar los servicios.



Orquestación: Docker Compose para administrar la aplicación y la base de datos.



Pruebas: pytest para verificar el comportamiento de la aplicación.



Integración continua: Jenkins, GitHub Actions y CircleCI.



## 3\. Evidencias requeridas


Las capturas de cada uno de los procesos está en el documento, ya que en el bloc de notas no me lo permite insertar.


1. **Construcción de imagen:** salida de `docker build -t proyecto-docker-app:manual ./app`.

2. **Docker Compose:** salida de `docker compose up --build -d`.
3. **Contenedores activos:** salida de `docker ps` donde aparezcan `app` y `db`.
4. **Red:** salida de `docker network inspect NOMBRE\_REAL\_DE\_LA\_RED`.
5. **Comunicación:** resultado de POST a `/mensajes` y luego GET a `/mensajes` mostrando el dato guardado y leído.
6. **CI:** captura del check verde de GitHub Actions.



## 4\. Prueba de comunicación

**4.1 Jenkins**



Se instaló Jenkins LTS mediante Docker Compose.



Se utilizó Jenkins Configuration as Code (JCasC) para establecer la configuración inicial del servidor.



Se creó un pipeline mediante el archivo Jenkinsfile con las siguientes etapas:



* Descargar el código del repositorio.
* Ejecutar las pruebas automatizadas en un contenedor Python temporal.
* Construir y levantar los servicios Docker.
* Ejecutar una prueba de integración entre Flask y MySQL.
* Limpiar los contenedores y recursos temporales al finalizar.
* Resultado: ejecución exitosa.
* Tiempo registrado: 1 minuto y 40 segundos (100 segundos).



**4.2 GitHub Actions**



Se configuró el archivo .github/workflows/docker-ci.yml.



El workflow se activa cuando se realizan cambios mediante push o pull request sobre la rama main.



Se definieron dos trabajos:



* Ejecutar pruebas automatizadas con pytest.
* Validar Docker Compose y construir las imágenes de Flask y MySQL.



Resultado: Exitoso.



Tiempo registrado: 44 segundos.



Observación: se presentaron advertencias relacionadas con la compatibilidad de las acciones utilizadas con Node.js 20. Estas advertencias no impidieron la ejecución exitosa, pero se recomienda actualizar las acciones a versiones compatibles.



**4.3 CircleCI**



Se creó el archivo .circleci/config.yml.



Se configuraron dos trabajos:



* pruebas: instala las dependencias y ejecuta las pruebas automatizadas.
* construir-imagenes: construye las imágenes Docker de Flask y MySQL.



El segundo trabajo depende de la finalización exitosa del primero.



Resultado: Exitoso.



Tiempo registrado: 44 segundos.



**Resultados de las pruebas automatizadas:**
Se implementaron tres pruebas utilizando pytest:



* test\_inicio\_responde\_correctamente: comprueba que la ruta principal responda correctamente.
* test\_mensaje\_vacio\_devuelve\_error: comprueba que un mensaje vacío genere una respuesta de error.
* test\_mensaje\_sin\_campo\_devuelve\_error: comprueba que una solicitud sin el campo mensaje sea rechazada.



Las tres pruebas finalizaron satisfactoriamente en la ejecución de Jenkins.



También se ejecutaron dentro de los trabajos de GitHub Actions y CircleCI.



**4.4 Comparación de herramientas**



Jenkins proporciona mayor control sobre la infraestructura y la configuración, aunque requiere administrar el servidor.



GitHub Actions facilita la integración con GitHub y permite ejecutar procesos automáticamente cuando se actualiza el repositorio.



CircleCI ofrece una alternativa de integración continua en la nube, organizada mediante trabajos y dependencias.



En las ejecuciones registradas, GitHub Actions y CircleCI tardaron menos que Jenkins. Sin embargo, los tiempos dependen de los recursos y condiciones de cada entorno.



No se realizó una medición económica real. Los costos dependerían del plan contratado, los minutos de ejecución y los recursos utilizados. Jenkins también requiere considerar los recursos de infraestructura donde se ejecuta.







## 5\. Conclusiones

La implementación permitió comprender la importancia de la integración continua en el desarrollo de software.



Durante el proceso se identificaron dificultades relacionadas con la configuración de Jenkins, la codificación de archivos y la descarga de dependencias. La solución de estos problemas permitió fortalecer los conocimientos sobre Docker, Git, automatización y diagnóstico de errores.



Considero que las tres herramientas cumplen funciones importantes. Jenkins ofrece control sobre el entorno de ejecución, mientras que GitHub Actions y CircleCI facilitan la automatización utilizando servicios en la nube.



Para este proyecto recomendaría GitHub Actions por su integración directa con el repositorio. Sin embargo, Jenkins es una alternativa valiosa cuando se necesita controlar la infraestructura y personalizar los procesos de integración continua.



## 6\. Referencias (formato APA)

Docker, Inc. (s. f.). *Docker Compose overview*. Docker Documentation. https://docs.docker.com/compose/

Docker, Inc. (s. f.). *Dockerfile reference*. Docker Documentation. https://docs.docker.com/reference/dockerfile/

Oracle. (s. f.). *MySQL 8.4 Reference Manual*. https://dev.mysql.com/doc/refman/8.4/en/

Pallets. (s. f.). *Flask documentation*. https://flask.palletsprojects.com/

