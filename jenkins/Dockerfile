
FROM jenkins/jenkins:lts-jdk21

USER root

# Instalar Docker CLI y Docker Compose
COPY --from=docker:cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker:cli /usr/local/libexec/docker/cli-plugins /usr/local/libexec/docker/cli-plugins

# Volver al usuario de Jenkins
USER jenkins

# Instalar plugins necesarios
COPY plugins.txt /usr/share/jenkins/ref/plugins.txt
RUN jenkins-plugin-cli --plugin-file /usr/share/jenkins/ref/plugins.txt

# Configuración de Jenkins como código
COPY casc/jenkins.yaml /usr/share/jenkins/ref/casc/jenkins.yaml

ENV CASC_JENKINS_CONFIG=/usr/share/jenkins/ref/casc/jenkins.yaml
