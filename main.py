
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de tareas")


class TareaNueva(BaseModel):
    titulo: str
    hecha: bool = False


class Tarea(TareaNueva):
    id: int


tareas: dict[int, Tarea] = {}
siguiente_id = 1


@app.get("/tareas")
def listar(hecha: bool | None = None) -> list[Tarea]:
    return [
        tarea
        for tarea in tareas.values()
        if hecha is None or tarea.hecha == hecha
    ]


@app.post("/tareas", status_code=201)
def crear(datos: TareaNueva) -> Tarea:
    global siguiente_id
    tarea = Tarea(id=siguiente_id, **datos.model_dump())
    tareas[tarea.id] = tarea
    siguiente_id += 1
    return tarea


@app.get("/tareas/resumen")
def resumen_tareas() -> dict[str, int]:
    total = len(tareas)
    hechas = sum(tarea.hecha for tarea in tareas.values())
    return {
        "total": total,
        "hechas": hechas,
        "pendientes": total - hechas,
    }


@app.put("/tareas/{tarea_id}")
def actualizar(tarea_id: int, datos: TareaNueva) -> Tarea:
    if tarea_id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    tarea = Tarea(id=tarea_id, **datos.model_dump())
    tareas[tarea_id] = tarea
    return tarea


@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return tareas[tarea_id]



@app.delete("/tareas/{tarea_id}")
def eliminar(tarea_id: int):
    if tarea_id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    del tareas[tarea_id]
    return {"mensaje": "Tarea eliminada correctamente"}
