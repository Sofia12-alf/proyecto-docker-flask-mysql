
import sys
from pathlib import Path
from datetime import datetime

import pytest

# Permite importar app.py desde la carpeta app
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import app as aplicacion


@pytest.fixture
def cliente():
    aplicacion.app.config["TESTING"] = True
    with aplicacion.app.test_client() as cliente:
        yield cliente


def test_inicio_responde_correctamente(cliente):
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.json["estado"] == "ok"


def test_mensaje_vacio_devuelve_error(cliente):
    respuesta = cliente.post(
        "/mensajes",
        json={"mensaje": ""}
    )

    assert respuesta.status_code == 400
    assert "error" in respuesta.json


def test_mensaje_sin_campo_devuelve_error(cliente):
    respuesta = cliente.post("/mensajes", json={})

    assert respuesta.status_code == 400
    assert "error" in respuesta.json
