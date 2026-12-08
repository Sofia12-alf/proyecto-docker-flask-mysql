pipeline {
    agent any

    options {
        timestamps()
    }

    environment {
        CI_PROJECT = "proyecto-ci-${BUILD_NUMBER}"
    }

    stages {
        stage('Descargar codigo') {
            steps {
                checkout scm
            }
        }

        stage('Pruebas automatizadas') {
            steps {
                sh '''
                    docker run --rm \
                      --volumes-from proyecto-docker-jenkins \
                      -w "$WORKSPACE" \
                      python:3.12.10-slim \
                      sh -c "pip install --no-cache-dir -r requirements-dev.txt && python -m pytest -v tests"
                '''
            }
        }

        stage('Construir y levantar servicios') {
            steps {
                sh '''
                    cp .env.example .env

                    docker compose \
                      -p "$CI_PROJECT" \
                      -f docker-compose.yml \
                      -f docker-compose.ci.yml \
                      config --quiet

                    docker compose \
                      -p "$CI_PROJECT" \
                      -f docker-compose.yml \
                      -f docker-compose.ci.yml \
                      up -d --build
                '''
            }
        }

        stage('Prueba de integracion') {
            steps {
                sh '''
                    docker compose \
                      -p "$CI_PROJECT" \
                      -f docker-compose.yml \
                      -f docker-compose.ci.yml \
                      exec -T app python -c 'import json, urllib.request; base="http://127.0.0.1:5000"; req=urllib.request.Request(base+"/mensajes", data=json.dumps({"mensaje":"Prueba Jenkins"}).encode(), headers={"Content-Type":"application/json"}, method="POST"); print(urllib.request.urlopen(req).read().decode()); resultado=urllib.request.urlopen(base+"/mensajes").read().decode(); assert "Prueba Jenkins" in resultado; print("Integracion Flask-MySQL correcta")'
                '''
            }
        }
    }

    post {
        always {
            sh '''
                docker compose \
                  -p "$CI_PROJECT" \
                  -f docker-compose.yml \
                  -f docker-compose.ci.yml \
                  down -v --remove-orphans || true

                rm -f .env
            '''
        }
    }
}
