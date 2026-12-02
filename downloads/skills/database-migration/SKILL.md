---
name: database-migration
description: "Analizar cambios DDL, índices, locks, rollback, backfill y compatibilidad de versiones."
---

# SQL y migraciones

1. Inspecciona el esquema actual, volumen, motor de base de datos y herramienta de migración.
2. Evalúa bloqueos, compatibilidad con despliegues antiguos, backfill, índices y cambios reversibles.
3. Ensaya en una base de desarrollo con datos sintéticos y prepara verificación y recuperación.

## Validacion
Migración revisada, prueba en DB de desarrollo y plan de reversión.

## Ejemplo
Añade un índice y una restricción a reservas; analiza bloqueos y cómo desplegar el cambio sin romper la versión previa.
