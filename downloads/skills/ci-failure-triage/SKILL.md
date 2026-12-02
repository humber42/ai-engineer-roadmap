---
name: ci-failure-triage
description: "Identificar job, versión, entorno, logs y primer fallo relevante; reproducir localmente."
---

# Diagnóstico de CI/CD

1. Lee el job fallido, comandos, versiones, configuración y el primer error relevante.
2. Reproduce en un entorno equivalente o identifica qué evidencia falta; evita reintentos ciegos.
3. Corrige el problema acotado y ejecuta las verificaciones; distingue ejecución local y pipeline remoto.

## Validacion
Causa probable o confirmada con evidencia, fix acotado y pipeline verificado.

## Ejemplo
Analiza el fallo de integración en CI que no aparece en local. Comprueba entorno y servicios antes de cambiar el código.
