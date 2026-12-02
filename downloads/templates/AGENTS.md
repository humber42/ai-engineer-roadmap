# AGENTS.md — plantilla de repositorio

## Proyecto y restricciones
- Mantener el comportamiento existente fuera del alcance de la tarea.
- No añadir dependencias, cambiar contratos públicos o migraciones sin explicar y acordar el impacto.
- No exponer secretos ni enviar datos privados a proveedores externos sin autorización.

## Comandos del proyecto (sustituir por los reales)
- Build: `<comando>`
- Tests: `<comando>`
- Lint / typecheck: `<comando>`
- Integración: `<comando>`

## Convenciones
- Consultar arquitectura cuando el cambio cruce capas o servicios.
- Consultar contrato OpenAPI cuando cambien endpoints.
- Consultar documentación de datos cuando cambie persistencia.
- Aplicar skills relevantes, no cargar todas por defecto.

## Entrega
- Plan breve para cambios no triviales; una tarea por cambio acotado.
- Pruebas que cubran éxito, fallos y límites; ejecutar las apropiadas.
- Informar comandos y resultados reales, supuestos y puntos no verificados.
- No hacer merge, despliegue ni operaciones destructivas sin autorización.
