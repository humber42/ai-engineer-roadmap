---
name: refactor-safe
description: "Preservar comportamiento; crear red de tests, trabajar por pasos y revisar compatibilidad."
---

# Refactorización segura

1. Identifica el comportamiento y los límites públicos que deben permanecer invariantes.
2. Construye tests de caracterización antes de tocar la estructura y cambia en pasos pequeños.
3. Compara resultados y complejidad; no mezcles funcionalidades ni actualizaciones ajenas.

## Validacion
Tests sin regresión y reducción comprobable de complejidad; sin scope creep.

## Ejemplo
Refactoriza este servicio de validación sin cambiar respuestas HTTP, reglas ni mensajes. Muestra las pruebas que preservan el contrato.
