---
name: agent-tool-contract
description: "Definir schema, auth, límites, idempotencia, errores y efectos secundarios."
---

# Diseño de tools / MCP

1. Especifica nombre, esquema de entrada/salida, permisos y efectos de la herramienta.
2. Valida argumentos fuera del LLM y limita credenciales, tiempo, reintentos y acciones destructivas.
3. Prueba errores, acceso denegado, idempotencia y aprobación humana antes de habilitar mutaciones sensibles.

## Validacion
Contrato, pruebas de permisos y aprobación para acciones sensibles.

## Ejemplo
Diseña una tool MCP para consultar reservas y otra para cancelar; aplica permisos separados y aprobación para la mutación.
