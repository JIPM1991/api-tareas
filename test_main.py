
import main
import pytest
from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


@pytest.fixture(autouse=True)
def limpiar_tareas(monkeypatch):
    monkeypatch.setattr(main, "tareas", {})
    monkeypatch.setattr(main, "siguiente_id", 1)


def test_crear_y_listar():
    respuesta = cliente.post(
        "/tareas",
        json={"titulo": "Estudiar FastAPI"}
    )
    assert respuesta.status_code == 201

    tarea = respuesta.json()
    assert tarea["titulo"] == "Estudiar FastAPI"
    assert tarea["hecha"] is False

    lista = cliente.get("/tareas").json()
    assert tarea in lista


def test_listar_sin_filtro_devuelve_todas():
    cliente.post("/tareas", json={"titulo": "Pendiente", "hecha": False})
    cliente.post("/tareas", json={"titulo": "Hecha", "hecha": True})

    respuesta = cliente.get("/tareas")

    assert respuesta.status_code == 200
    assert {tarea["titulo"] for tarea in respuesta.json()} == {
        "Pendiente",
        "Hecha",
    }


def test_listar_filtra_tareas_hechas():
    cliente.post("/tareas", json={"titulo": "Pendiente", "hecha": False})
    cliente.post("/tareas", json={"titulo": "Hecha", "hecha": True})

    respuesta = cliente.get("/tareas", params={"hecha": True})

    assert respuesta.status_code == 200
    assert [tarea["titulo"] for tarea in respuesta.json()] == ["Hecha"]


def test_listar_filtra_tareas_pendientes():
    cliente.post("/tareas", json={"titulo": "Pendiente", "hecha": False})
    cliente.post("/tareas", json={"titulo": "Hecha", "hecha": True})

    respuesta = cliente.get("/tareas", params={"hecha": False})

    assert respuesta.status_code == 200
    assert [tarea["titulo"] for tarea in respuesta.json()] == ["Pendiente"]


def test_listar_sin_coincidencias_devuelve_lista_vacia():
    cliente.post("/tareas", json={"titulo": "Hecha", "hecha": True})

    respuesta = cliente.get("/tareas", params={"hecha": False})

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_resumen_sin_tareas():
    respuesta = cliente.get("/tareas/resumen")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"total": 0, "hechas": 0, "pendientes": 0}


def test_resumen_con_tareas_hechas_y_pendientes():
    cliente.post("/tareas", json={"titulo": "Pendiente", "hecha": False})
    cliente.post("/tareas", json={"titulo": "Hecha", "hecha": True})

    respuesta = cliente.get("/tareas/resumen")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"total": 2, "hechas": 1, "pendientes": 1}


def test_resumen_calcula_cantidades_correctamente():
    cliente.post("/tareas", json={"titulo": "Pendiente 1", "hecha": False})
    cliente.post("/tareas", json={"titulo": "Hecha 1", "hecha": True})
    cliente.post("/tareas", json={"titulo": "Pendiente 2", "hecha": False})
    cliente.post("/tareas", json={"titulo": "Hecha 2", "hecha": True})
    cliente.post("/tareas", json={"titulo": "Pendiente 3", "hecha": False})

    respuesta = cliente.get("/tareas/resumen")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"total": 5, "hechas": 2, "pendientes": 3}


def test_consultar_tarea_existente_por_id():
    creada = cliente.post(
        "/tareas",
        json={"titulo": "Consultar tarea", "hecha": False},
    ).json()

    respuesta = cliente.get(f"/tareas/{creada['id']}")

    assert respuesta.status_code == 200
    assert respuesta.json() == creada


def test_consultar_tarea_inexistente_devuelve_404():
    respuesta = cliente.get("/tareas/999")

    assert respuesta.status_code == 404


def test_actualizar_tarea_para_marcarla_como_hecha():
    creada = cliente.post(
        "/tareas",
        json={"titulo": "Marcar como hecha", "hecha": False},
    ).json()

    respuesta = cliente.put(
        f"/tareas/{creada['id']}",
        json={"titulo": creada["titulo"], "hecha": True},
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["hecha"] is True


def test_eliminar_tarea_existente():
    creada = cliente.post(
        "/tareas",
        json={"titulo": "Eliminar tarea", "hecha": False},
    ).json()

    respuesta = cliente.delete(f"/tareas/{creada['id']}")

    assert respuesta.status_code == 200
    assert creada["id"] not in [
        tarea["id"] for tarea in cliente.get("/tareas").json()
    ]


def test_eliminar_tarea_inexistente_devuelve_404():
    respuesta = cliente.delete("/tareas/999")

    assert respuesta.status_code == 404
