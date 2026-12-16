# BITÁCORA DE REVISIÓN DE CÓDIGO
**Actividad:** AA1 – Programar con agentes de IA  
**Proyecto:** API de tareas con FastAPI  
**Herramienta utilizada:** GitHub Copilot en modo Agent

| N.º | Qué le pedí al agente | Qué generó | Qué acepté, corregí o rechacé | Por qué |
|---|---|---|---|---|
| 1 | Implementar un filtro para consultar tareas hechas y pendientes. | Modificó `main.py` para recibir el parámetro opcional `hecha` y agregó pruebas para los diferentes escenarios. | Acepté la implementación y las pruebas. | Porque permite consultar todas las tareas o filtrarlas por estado sin crear endpoints adicionales. |
| 2 | Verificar que las pruebas del filtro fueran independientes. | Incorporó un fixture con `monkeypatch` para reiniciar las tareas y el identificador antes de cada prueba. | Acepté el mecanismo de aislamiento. | Porque evita que los datos de una prueba interfieran con los resultados de otra. |
| 3 | Agregar pruebas para consultar, actualizar y eliminar tareas, incluyendo errores 404. | Añadió cinco pruebas en `test_main.py` y ejecutó `pytest -v`. | Acepté las pruebas después de revisar el código y comprobar que las diez pruebas pasaron. | Porque verifican el comportamiento de los endpoints y los errores esperados, sin modificar innecesariamente `main.py`. |

| 4 | Crear un endpoint GET `/tareas/resumen` para conocer el total de tareas, las completadas y las pendientes. | Agregó el endpoint en `main.py` y tres pruebas automáticas en `test_main.py`. | Acepté la implementación después de revisar la ubicación del endpoint, la lógica de cálculo y las pruebas. | Porque permite obtener estadísticas de las tareas y comprobar que los cálculos funcionan en escenarios vacíos y con diferentes estados. |
## Resultados de la validación

Se ejecutó el comando pytest -v y se obtuvo el resultado de 13 pruebas aprobadas.

Las pruebas verificaron la creación, consulta, actualización, eliminación y filtrado de tareas, así como las respuestas de error cuando se consulta o elimina una tarea inexistente.

## Reflexión

Durante esta actividad comprendí la importancia de revisar el código generado por un agente de inteligencia artificial antes de aceptarlo. También aprendí que las pruebas automáticas permiten verificar el comportamiento de una aplicación y detectar posibles errores. El uso de GitHub Copilot facilitó el desarrollo, pero fue necesario analizar sus propuestas y comprobar los resultados para tomar decisiones justificadas.