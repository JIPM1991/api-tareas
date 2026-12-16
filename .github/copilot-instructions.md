# Instrucciones para GitHub Copilot

## Entorno y tecnologías
- Utilizar Python 3.
- Utilizar FastAPI y Pydantic v2.
- Mantener los datos de las tareas en memoria.

## Reglas de desarrollo
- Escribir nombres de funciones y variables en español.
- Mantener el código sencillo y fácil de comprender.
- No agregar dependencias nuevas sin justificación.
- Utilizar HTTPException para manejar errores HTTP.
- Devolver los códigos de estado apropiados, especialmente 404 y 422.

## Pruebas
- Cada nueva funcionalidad debe incluir pruebas en `test_main.py`.
- Utilizar FastAPI TestClient para probar los endpoints.
- Verificar tanto los casos exitosos como los errores.
- Ejecutar `pytest` después de cada cambio.

## Forma de trabajar
- Antes de modificar archivos, explicar el plan de implementación.
- Implementar una funcionalidad a la vez.
- Explicar los cambios realizados.
- Revisar los resultados de las pruebas antes de dar por terminada una tarea.