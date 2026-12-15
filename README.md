# Helping Roguelike – juego 3D como APK con actualizaciones automáticas

## Cómo funciona
- `www/game.html` es el juego completo (usa `www/three.min.js`, así que funciona sin internet).
- `www/index.html` es un lanzador: al abrir la app, si hay internet carga la ÚLTIMA versión publicada en GitHub Pages; si no hay internet, usa la copia que viene dentro del APK.
- Cada vez que haces `push` a la rama `main`, GitHub Actions:
  1. Publica `www/` en GitHub Pages → todos los que abran la app reciben la actualización, sin reinstalar nada.
  2. Construye el APK y lo deja en Releases con un enlace fijo.

## Configuración (una sola vez)
1. Crea un repositorio **público** en GitHub y sube todo el contenido de esta carpeta a la rama `main`
   (`git init`, `git add .`, `git commit -m "primera version"`, `git remote add origin ...`, `git push -u origin main`).
2. En el repositorio: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Ve a la pestaña **Actions** y espera a que termine el workflow "Publicar juego y construir APK" (5–10 min la primera vez).
4. Descarga el APK desde:
   `https://github.com/TU_USUARIO/TU_REPO/releases/latest/download/helping-roguelike.apk`
   Ese enlace no cambia. Pásalo a quien quieras. Hay que permitir "instalar apps de orígenes desconocidos" en el teléfono.

## Para actualizar el juego
1. Cambia `www/game.html`.
2. `git add . && git commit -m "mejoras" && git push`.
3. En 1–2 minutos todos los que abran la app (con internet) verán la nueva versión.

Solo necesitas que la gente instale un APK nuevo si cambias algo nativo (icono, nombre, permisos, orientación).
Si quieres que el juego también se juegue en el navegador: `https://TU_USUARIO.github.io/TU_REPO/`

## Notas
- El APK sale firmado con la llave de depuración: sirve para instalar directamente. Para Google Play hace falta una llave de release y un AAB.
- El juego es pesado en gráficos; en móviles viejos puede ir lento.
- Los controles táctiles son: arrastrar para moverte y el botón 🔥 para disparar al enemigo más cercano.
