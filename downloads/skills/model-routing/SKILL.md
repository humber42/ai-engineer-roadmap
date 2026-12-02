---
name: model-routing
description: "Configurar allowlist, privacidad, capacidades, cuota, retries, fallback y observabilidad."
---

# Gateway y routing de modelos

1. Clasifica cada tarea por privacidad, capacidades, presupuesto, latencia y modelo elegible.
2. Define límites de cuota, circuit breakers y fallback solo entre rutas permitidas.
3. Prueba agotamiento de cuota, timeout, fallo de validación y bloqueo de datos privados sin fallback cloud.

## Validacion
Tests de 429, timeout, ruta privada, rechazo y presupuesto agotado.

## Ejemplo
Diseña un router local/cloud con presupuesto cero de API, que nunca envíe repositorios privados a un proveedor no autorizado.
