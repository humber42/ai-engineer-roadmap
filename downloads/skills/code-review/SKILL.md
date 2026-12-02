---
name: code-review
description: "Revisar diff, lógica, seguridad, compatibilidad, concurrencia y pruebas; priorizar hallazgos."
---

# Revisión de PR

1. Lee el objetivo del PR y su diff, siguiendo las rutas de datos y control afectadas.
2. Busca fallos reproducibles de lógica, seguridad, compatibilidad y cobertura; distingue hechos de hipótesis.
3. Ordena hallazgos por impacto, con evidencia y una corrección concreta; señala también las pruebas no ejecutadas.

## Validacion
Hallazgos con severidad, archivo/línea y corrección; sin inventar defectos.

## Ejemplo
Revisa este diff como reviewer independiente. Prioriza errores que puedan causar regresiones y cita archivo/línea.
