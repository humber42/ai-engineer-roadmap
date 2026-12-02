---
name: bug-triage
description: "Reproducir, capturar stack trace, reducir caso y formular hipótesis; consultar docs oficiales si persiste."
---

# Diagnosticar errores

1. Reproduce el fallo con la versión y entorno correctos, sin alterar datos de producción.
2. Aísla la primera causa relevante; contrasta hipótesis con logs y un test que falle.
3. Aplica la corrección mínima y ejecuta el test de reproducción y las regresiones afectadas.

## Validacion
Test de reproducción, causa sustentada, corrección mínima y verificación.

## Ejemplo
Este endpoint devuelve 500 al cancelar una reserva inexistente. Reproduce, identifica la causa, propone un fix y verifica la respuesta esperada.
