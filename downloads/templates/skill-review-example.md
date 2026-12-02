# Ejemplo educativo de contenido para SKILL.md (adaptar y validar)

```markdown
---
name: code-review
description: Revisar diffs de código antes de integrar un PR, con foco en fallos de lógica, seguridad, compatibilidad y cobertura demostrables.
---

# Procedimiento
1. Leer el diff, el objetivo y convenciones pertinentes.
2. Identificar invariantes, permisos, errores y concurrencia.
3. Rastrear evidencia a código y tests; no inventar hallazgos.
4. Priorizar hallazgos por severidad, archivo/línea, impacto y corrección.
5. Declarar comandos, resultados reales y aspectos sin verificar.

# Límites
No modificar archivos durante la revisión. No leer ni divulgar secretos. No aprobar ni integrar sin autorización.
```

Este es un ejemplo de referencia, no un paquete de skill instalado. Evalúalo con PRs de prueba, verifica activación, resultados y ausencia de cambios y adapta ubicación/metadatos al agente que uses.
