# Laboratorio: router local / free cloud

Python 3.10+; biblioteca estándar, sin dependencias. El modo normal es **simulado**, no ejecuta LLMs ni llama a la red. Desde la carpeta `lab`:

```sh
python router.py --task simple --privacy public
python router.py --task complex --privacy public --simulate-failure
python router.py --task complex --privacy private --no-local
python -m unittest -v
```

El tercer comando debe devolver `unavailable` y código de salida 1. El resto de las simulaciones válidas muestran una ruta y una traza. La suite prueba decisiones, rechazo de fallback privado, 429, errores no transitorios, precios y adaptadores mediante mocks.

## Opcional: modelo local real

1. Instala Ollama (https://ollama.com/download) y descarga un modelo local, por ejemplo `ollama pull qwen3:4b`. Si se requiere aislamiento, desconecta la red después de la descarga y verifica que Ollama no use modelos cloud ni herramientas externas.
2. Inicia Ollama si no está activo (`ollama serve`).
3. `python router.py --live-local --privacy private --prompt "Resume este texto de prueba"`.

El adaptador llama únicamente a `127.0.0.1:11434/api/chat`, sin proxies de entorno ni redirecciones. El límite de contexto se configura a 4096 y el de generación a 256. Verifica que el modelo está realmente instalado localmente, que la infraestructura está autorizada y que su rendimiento es suficiente. El laboratorio no controla las conexiones internas de Ollama; no es una garantía de aislamiento por sí solo.

## Opcional: modelo gratuito externo real

Solo datos **públicos o sintéticos**, con consentimiento y condiciones del proveedor revisadas. No usar repositorios privados. Configura una clave de OpenRouter en la variable de entorno `OPENROUTER_API_KEY` (no la escribas en código ni commits).

```sh
python router.py --live-cloud --privacy public --task complex --prompt "Explica una arquitectura de ejemplo"
# Cascada real con ambos adaptadores, si están disponibles:
python router.py --live-local --live-cloud --privacy public --task complex --prompt "Clasifica una incidencia ficticia"
```

El modelo por defecto es `openrouter/free`. Puedes seleccionar un ID exacto que termine en `:free` mediante `--free-model`, tras verificar disponibilidad y condiciones. El adaptador exige que el catálogo anuncie precio cero para prompt y completion y para los demás campos de precio, si están presentes. Si el precio no puede verificarse, el router se detiene; no pasa automáticamente a un modelo de pago. No se incluyen herramientas externas, plugins de búsqueda ni modelos pagados. Aun así, los planes, cuotas y condiciones pueden cambiar: confirma que tu cuenta y el modelo permiten la inferencia gratuita, configura límites y revisa el uso en el portal del proveedor. El código no elude cuotas.

Los errores transitorios intentan una segunda ruta elegible como máximo (no repiten la misma llamada). Los errores de autorización, política y configuración bloquean la ejecución; no se busca otro proveedor para saltar restricciones. No hay retry automático y se evita interpretar un 429 como permiso para continuar en el mismo proveedor. En producción, respeta `Retry-After`, usa cola/cooldown y límites globales.

Documentación:
- https://docs.ollama.com/api/chat
- https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion
- https://openrouter.ai/docs/guides/routing/routers/free-router

## Límites del ejemplo

No es un gateway de producción. La política es un parámetro manual; una aplicación real debe clasificar en el backend según identidad, tenant y datos. La validación solo comprueba texto no vacío; añade schema, reglas de negocio, evaluaciones y detección de rechazos. Las capacidades se asumen para el laboratorio; prueba cada modelo con tu benchmark. No incluye autenticación, cola persistente, cache, streaming, rate limiter distribuido, herramientas con efectos ni deadline global duro. La salida se imprime localmente: no la redirijas a logs compartidos si es sensible. Los adaptadores reales se verificaron con mocks y documentación, **no se realizaron llamadas de inferencia reales**, pues no se dispone de claves ni un servidor local en este entorno. Las simulaciones no prueban calidad de los modelos.
