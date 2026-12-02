---
name: performance-profiling
description: "Medir baseline, perfil y cuello de botella antes de optimizar; comprobar p95 y recursos."
---

# Rendimiento

1. Define carga y métricas reproducibles; mide el baseline con datos y entorno comparables.
2. Identifica el cuello de botella mediante trazas, perfiles, planes SQL o métricas del runtime.
3. Aplica una mejora, repite la medición y compara latencia, throughput y uso de recursos.

## Validacion
Comparación reproducible y tradeoffs; no atribuir mejoras sin medición.

## Ejemplo
Investiga una latencia p95 alta en el endpoint de validación. No optimices sin medir; compara antes y después.
