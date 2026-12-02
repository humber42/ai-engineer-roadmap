# AI Engineer Field Guide

El sitio estático vive en `public/`. Para abrirlo en local desde PowerShell:

```powershell
py -m http.server 8000 --bind 127.0.0.1 --directory public
```

Abre <http://127.0.0.1:8000/>. Si usas Cloudflare Tunnel, apunta
`cloudflared tunnel --url http://127.0.0.1:8000` a ese servidor.

## Cloudflare Workers

Conecta el repositorio al Worker `ai-engineer-roadmap`. Configura la rama de
producción en `main`, usa la raíz del repositorio y deja vacío el comando de
compilación. El comando de despliegue es `npx wrangler deploy`.
Wrangler publica `public/` y sirve `404.html` para las rutas inexistentes.

## Cloudflare Pages

Si el proyecto existente tiene un dominio `pages.dev`, usa la integración de
Git en Pages con la rama de producción `main` y el preset **None**. Configura el
directorio raíz en `public`, deja vacío el comando de compilación y usa `.` como
directorio de salida para publicar el contenido de esa carpeta.
