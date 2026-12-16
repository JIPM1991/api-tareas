# COMPARACIÓN DE MODELOS DE INTELIGENCIA ARTIFICIAL

**Actividad:** AA1 – Programar con agentes de IA  
**Problema evaluado:** Crear una función en Python para validar el formato de una cédula colombiana y desarrollar pruebas automáticas con pytest.

## 1. Modelos evaluados

Se utilizó el mismo prompt en tres modelos: Google Gemini, DeepSeek y Claude, con el propósito de comparar la calidad del código, las pruebas propuestas, los posibles errores y la claridad de las explicaciones.

## 2. Resultados

| Criterio | Gemini | DeepSeek | Claude |
|---|---|---|---|
| Organización del código | Buena | Buena | Buena |
| Pruebas automáticas | Propuso pruebas variadas | Propuso pruebas parametrizadas | Propuso pruebas parametrizadas y casos límite |
| Resultado de ejecución | No verificado independientemente | Reportó 30 pruebas aprobadas | Reportó 22 pruebas aprobadas |
| Errores o limitaciones | Valida formato, no autenticidad | Presentó un algoritmo de módulo 11 sin sustento suficiente como regla general de cédulas | Asume una longitud de 6 a 10 dígitos y valida formato, no identidad |
| Claridad de explicación | Alta | Alta | Alta |

## 3. Conclusión

La comparación permitió identificar que los modelos de inteligencia artificial pueden generar código funcional y pruebas automáticas, pero sus respuestas no deben aceptarse sin revisión.

Gemini presentó una solución sencilla y fácil de comprender. DeepSeek propuso una solución más elaborada, pero incluyó una afirmación técnica que requería verificación. Claude presentó una implementación organizada, pruebas automatizadas y una aclaración sobre las limitaciones de su función.

Esta experiencia demuestra la importancia de revisar el código, contrastar la información y ejecutar las pruebas antes de aceptar las soluciones generadas por inteligencia artificial.

**Nota:** Las reglas de longitud utilizadas en este ejercicio son supuestos para validar el formato y no constituyen una verificación oficial de la cédula colombiana.