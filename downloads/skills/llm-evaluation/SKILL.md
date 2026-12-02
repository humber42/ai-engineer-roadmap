---
name: llm-evaluation
description: "Crear dataset, rúbrica, baseline, casos adversariales y métricas por versión."
---

# Evaluaciones de LLM

1. Establece el objetivo medible, casos representativos, criterios y conjunto de referencia.
2. Ejecuta modelos/prompts con la misma configuración y validadores; registra versión y errores.
3. Compara métricas y fallos, calibra jueces si se usan, y fija umbrales de regresión antes de liberar.

## Validacion
Reporte reproducible con fallos, comparación y gate de regresión.

## Ejemplo
Crea una suite de evals para un asistente RAG que mida citas correctas, abstención y resistencia a instrucciones maliciosas.
