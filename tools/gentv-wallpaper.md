# Fondo animado propio en GenTV (método exacto)

GenTV renderiza el fondo activo desde su **catálogo de galería**
(`wallpaper-gallery-catalog.json`). Copiar el video y marcarlo en las prefs
**no alcanza**: si no se agrega el item a ese catálogo, el fondo no se renderiza.
Requiere **root**.

## Rutas (datos de GenTV)

```
/data/data/com.gentv.tv/files/user_wallpapers/      # videos + previews
/data/data/com.gentv.tv/files/wallpaper-gallery-catalog.json
/data/data/com.gentv.tv/shared_prefs/launcher_settings.xml
/data/data/com.gentv.tv/shared_prefs/wallpaper_downloads.xml
/data/data/com.gentv.tv/shared_prefs/wallpaper_downloads_imported.xml
```

## 1) Preparar el video

MP4 H.264, 1080p, sin audio, `+faststart`. Generá también una preview JPG:

```bash
ffmpeg -i entrada.mov -c:v copy -an -movflags +faststart salida.mp4
ffmpeg -i salida.mp4 -vframes 1 -q:v 3 salida.preview.jpg
```

## 2) Averiguar el UID de GenTV (cambia por equipo)

```bash
adb shell su -c "stat -c '%U' /data/data/com.gentv.tv"   # ej: u0_a130
```

Usá ese UID (lo llamamos `APPUID`) como dueño de los archivos que copies.

## 3) Colocar los archivos y registrar

Elegí un `ID` (`user_video_<uuid>`) y un `CAT` (id de catálogo, ej. `animado-001`).
Con `am force-stop com.gentv.tv` antes de editar:

1. Copiar `salida.mp4` -> `user_wallpapers/<ID>.mp4` y `salida.preview.jpg` ->
   `user_wallpapers/<ID>.preview.jpg`; `chown APPUID:APPUID`, `chmod 600`.
2. Agregar `<ID>` al set de `wallpaper_downloads_imported.xml`.
3. Agregar la entrada `CAT -> {id:ID, path:...}` en `wallpaper_downloads.xml`.
4. **Agregar el item a `wallpaper-gallery-catalog.json`** (imprescindible): una
   categoría con un item `{id: CAT, kind:"video", path, preview}`.
5. Activar en `launcher_settings.xml`:
   `bundled_wallpaper = <ID>` y `wallpaper_active_catalog_id = <CAT>`.

Reiniciá GenTV. El fondo animado queda activo.

## Notas

- **Opacidad del dock:** `dock_opacity` en `launcher_settings.xml`
  (`0` = barra invisible; la UI solo ofrece 30/50/70/100).
- **Iconos propios del dock:** NO se pueden. `files/app-icons/index.json` es un
  catálogo de la nube de GenTV y se reescribe en cada sync.
- **Orden del dock:** solo desde la UI de GenTV. Editar `desktop-state.json` lo
  revierte a los valores por defecto.

## Videos gratis (sin copyright)

[Pexels](https://pexels.com/videos) · [Pixabay](https://pixabay.com/videos) ·
[Mixkit](https://mixkit.co/free-stock-video) · [Coverr](https://coverr.co)
