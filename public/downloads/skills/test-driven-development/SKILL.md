---
name: test-driven-development
description: "Crear tests de comportamiento antes de implementar; revisar negativos, bordes y datos."
---

# TDD y regresiones

1. Expresa un comportamiento observable en un test que falle por la razón esperada.
2. Implementa el mínimo para que pase, luego refactoriza preservando el contrato.
3. Añade casos límite, errores y concurrencia donde proceda; ejecuta la suite pertinente.

## Validacion
Evidencia red/green cuando sea posible; tests que fallan ante el bug original.

## Ejemplo
Implementa el rechazo de reservas solapadas con TDD. Incluye límites adyacentes y un caso de concurrencia.
