# onn4k-pro-kit

**Guía completa para liberar, rootear, limpiar y personalizar el reproductor onn 4K / onn 4K Pro (Android TV / Google TV).**
*Complete guide to unlock, root, debloat, ad-block and customize the Walmart onn 4K Pro Android TV box.*

> Todo se hace **desde la computadora por ADB**: desbloqueo de bootloader, root con Magisk, bloqueo de anuncios a nivel de sistema, eliminación de apps basura (debloat), launcher limpio y YouTube sin anuncios. Sin depender de la nube del fabricante.

**Palabras clave / keywords:** onn 4k pro, onn 4k root, onn 4k unlock bootloader, android tv root, magisk android tv, adblock android tv, youtube sin anuncios android tv, tizentube, debloat android tv, google tv root.

---

## ⚠️ Advertencia

- Esto **anula la garantía** y puede **brickear** el equipo si te saltás pasos. Hacelo entendiendo cada comando.
- El desbloqueo del bootloader **borra todos los datos** del dispositivo (factory reset).
- Es para **tu propio equipo**. Vos sos responsable de lo que instales en él.
- Esta guía documenta la configuración de un equipo propio; cada quien instala el software que decida.

---

## Índice

1. [Requisitos](#1-requisitos)
2. [Conectar desde la computadora (ADB inalámbrico)](#2-conectar-desde-la-computadora-adb-inalámbrico)
3. [Desbloqueo del bootloader](#3-desbloqueo-del-bootloader)
4. [Root con Magisk](#4-root-con-magisk)
5. [Bloquear actualizaciones OTA](#5-bloquear-actualizaciones-ota)
6. [Bloqueo de publicidad a nivel de sistema](#6-bloqueo-de-publicidad-a-nivel-de-sistema)
7. [Debloat: quitar apps basura](#7-debloat-quitar-apps-basura)
8. [Launcher limpio: GenTV](#8-launcher-limpio-gentv)
9. [YouTube sin anuncios: TizenTube Cobalt](#9-youtube-sin-anuncios-tizentube-cobalt)
10. [Instalar tus propias apps](#10-instalar-tus-propias-apps)
11. [Limpieza de memoria y caché](#11-limpieza-de-memoria-y-caché)
12. [Mantener la guía actualizada](#12-mantener-la-guía-actualizada)
13. [Colaboraciones](#13-colaboraciones)
14. [Créditos](#14-créditos)
15. [Licencia](#15-licencia)

---

## 1. Requisitos

- Reproductor **onn 4K** u **onn 4K Pro** (Android 12/13/14).
- Una **computadora** (Linux, macOS o Windows) con **ADB** y **fastboot** instalados (`platform-tools` de Android).
- La imagen de arranque **boot.img** correspondiente **al firmware exacto** que tiene tu equipo (mismo build).
- Cable/USB para el modo fastboot, y la misma red Wi‑Fi para la computadora y el reproductor.

Verificá ADB:

```bash
adb version
fastboot --version
```

---

## 2. Conectar desde la computadora (ADB inalámbrico)

El onn no siempre expone ADB por USB-datos, así que lo más cómodo es **ADB inalámbrico**.

1. En el equipo: **Ajustes → Sistema → Acerca de** → tocá 7 veces **Compilación de Android TV OS** para activar **Opciones de desarrollador**.
2. **Opciones de desarrollador → Depuración inalámbrica → Activar**.
3. Entrá en **Vincular dispositivo con código de sincronización**. Te muestra `IP:PUERTO` y un **código de 6 dígitos**.
4. En la computadora:

```bash
adb pair IP:PUERTO_DE_VINCULACION      # te pide el código de 6 dígitos
adb connect IP:PUERTO_DE_CONEXION      # el puerto de conexión es distinto al de vinculación
adb devices                            # debe aparecer "device"
```

> **Dato:** el **puerto de conexión cambia en cada reinicio** y la vinculación no sobrevive al reinicio. Si perdés la conexión, repetí el paso de vinculación.
>
> Para trabajar cómodo, exportá el serial una sola vez por sesión:
>
> ```bash
> export ANDROID_SERIAL=IP:PUERTO_DE_CONEXION
> ```

Un **puente TCP local** (un pequeño relay en `127.0.0.1:15555` que reenvía al equipo) ayuda a mantener una dirección estable aunque cambie el puerto; es opcional pero muy útil para scripts.

---

## 3. Desbloqueo del bootloader

> El desbloqueo **borra todos los datos**. Hacelo antes de configurar nada.

1. Arrancá el equipo en **fastboot / bootloader** (desde `adb reboot bootloader`, o la combinación de botones de tu modelo).
2. Comprobá el estado:

```bash
fastboot getvar unlocked
```

3. Desbloqueá (el comando exacto depende del modelo/plataforma Amlogic del onn):

```bash
fastboot flashing unlock
# algunos builds usan: fastboot oem unlock
```

4. Confirmá en pantalla con el control. El equipo se reinicia y hace **factory reset**.

> El método concreto de desbloqueo del onn depende de su firmware y plataforma. Buscá el procedimiento específico de **tu** build en la comunidad (foros de Android TV / XDA) antes de ejecutarlo. Verificá siempre que el `boot.img` que uses sea del **mismo build** instalado.

---

## 4. Root con Magisk

Root por el método estándar de **parcheo de boot.img** (no toca `/system`, es *systemless*).

1. Instalá la app **Magisk** (APK oficial): <https://github.com/topjohnwu/Magisk/releases>
2. Copiá al equipo el **boot.img** exacto de tu firmware y, en Magisk, **Instalar → Seleccionar y parchear un archivo** → elegí ese `boot.img`. Genera un `magisk_patched-XXXX.img`.
3. Traé ese archivo a la computadora y flasheá en fastboot:

```bash
adb pull /sdcard/Download/magisk_patched-XXXX.img ./
adb reboot bootloader
fastboot flash boot ./magisk_patched-XXXX.img
fastboot reboot
```

4. Abrí Magisk y comprobá que diga **instalado**. Para comandos con root por ADB:

```bash
adb shell su -c "id"   # debe devolver uid=0(root)
```

> En algunos builds el binario `su` no está en el PATH; en ese caso usá la ruta que indique Magisk. Concedé el permiso de superusuario a **Shell** en Magisk → **Superusuario** la primera vez.

---

## 5. Bloquear actualizaciones OTA

Para que una actualización no te quite el root ni el desbloqueo:

```bash
# Deshabilitar el servicio/updater del sistema (requiere root)
adb shell su -c "pm disable-user --user 0 com.google.android.tungsten.setupwraith" 2>/dev/null
# Deshabilitar verificación de OTA / descargas automáticas
adb shell su -c "settings put global ota_disable_automatic_update 1"
```

> Ajustá los nombres de paquete al updater de tu build. También existen módulos de Magisk que "pausan" la OTA. **Nunca** apliques una OTA completa después de rootear sin saber qué cambia.

---

## 6. Bloqueo de publicidad a nivel de sistema

Dos capas que se complementan:

### a) Módulo Magisk de hosts (StevenBlack)

1. En Magisk activá **Hosts systemless** (Ajustes → "Systemless hosts").
2. Instalá un módulo de bloqueo con la lista **StevenBlack**:
   - StevenBlack hosts: <https://github.com/StevenBlack/hosts>
   - Módulo Magisk listo: <https://github.com/mikropsoft/StevenBlock>
3. Reiniciá y verificá:

```bash
adb shell su -c "wc -l /system/etc/hosts"   # miles de líneas = activo
```

### b) DNS privado con AdGuard

**Ajustes → Red e Internet → DNS privado → Nombre de host del proveedor:**

```
dns.adguard-dns.com
```

> Nota honesta: **ni los hosts ni el DNS bloquean los anuncios dentro de YouTube**, porque YouTube sirve anuncios desde los mismos dominios que el video. Para YouTube sin anuncios, usá TizenTube (sección 9).

---

## 7. Debloat: quitar apps basura

Quitar apps de sistema **solo para el usuario** (reversible, no borra del sistema):

```bash
adb shell pm uninstall --user 0 NOMBRE.DEL.PAQUETE
# revertir:
adb shell cmd package install-existing NOMBRE.DEL.PAQUETE
```

Listá lo instalado para decidir qué sacar:

```bash
adb shell pm list packages        # todo
adb shell pm list packages -3      # apps de usuario (terceros)
```

> Quitá solo lo que reconozcas como basura/telemetría. Si dudás, no lo toques. Para apps de sistema persistentes, un módulo Magisk con archivos `.replace` también sirve.

---

## 8. Launcher limpio: GenTV

**GenTV** es un launcher libre (MIT) para Android TV, limpio y en español.

- Repo oficial: <https://github.com/Elaine-Lynn/GenTV>

Instalar y dejarlo de inicio:

```bash
adb install -r gentv-tv-vX.Y.Z.apk
# ponerlo como launcher por defecto:
adb shell cmd package set-home-activity com.gentv.tv/.MainActivity
```

Dentro de **Centro de control → Ajustes de GenTV** podés dejar:

- **Iconos circulares** (Tile shape).
- **Apps por fila** y **espaciado**.
- **Opacidad de la barra del dock** (la UI permite 30/50/70/100 %).

> **El orden del dock se arma desde la propia UI de GenTV** (apuntás un icono → botón menú → *Sustituir por otra app* / *Mover*). Editar sus archivos internos por root **no es confiable**: GenTV revierte el dock a los valores por defecto. Lo hecho desde la UI sí queda guardado.

### Fondo animado propio (opcional, con root)

GenTV toma los fondos de su **catálogo de galería**. Para agregar un video propio (MP4 H.264 1080p):

1. Copiá tu video a `files/user_wallpapers/user_video_<uuid>.mp4` (+ una `.preview.jpg`) dentro de los datos de GenTV.
2. Registralo en `wallpaper_downloads_imported.xml`, en `wallpaper_downloads.xml` (catálogo→id) **y en `wallpaper-gallery-catalog.json`** (este último es imprescindible, es de donde GenTV lee el fondo activo).
3. Activalo en `launcher_settings.xml` con `bundled_wallpaper` + `wallpaper_active_catalog_id`.

Videos gratis sin copyright: [Pexels](https://pexels.com/videos), [Pixabay](https://pixabay.com/videos), [Mixkit](https://mixkit.co/free-stock-video), [Coverr](https://coverr.co).

---

## 9. YouTube sin anuncios: TizenTube Cobalt

La mejor opción hoy para **YouTube sin anuncios** en Android TV, con la **interfaz oficial** (está construido sobre **Cobalt**, el mismo motor que usa el YouTube de las TVs): **ad-block + SponsorBlock + DeArrow**, sin root.

- Repo oficial: <https://github.com/reisxd/TizenTubeCobalt>

1. **Revisá la arquitectura** de tu equipo:

```bash
adb shell getprop ro.product.cpu.abi
# armeabi-v7a  -> cobalt-arm.apk (32 bits)
# arm64-v8a    -> cobalt-arm64.apk (64 bits)
```

2. Descargá el APK correcto desde la **release oficial de GitHub** y **verificá el sha256** con el que publica la release:

```bash
sha256sum cobalt-arm.apk
```

3. Instalá y abrí:

```bash
adb install -r cobalt-arm.apk
adb shell monkey -p io.gh.reisxd.tizentube.cobalt -c android.intent.category.LEANBACK_LAUNCHER 1
```

4. Vinculá tu cuenta de Google en la app (código en `yt.be/activate` o el QR). El bloqueo de anuncios y SponsorBlock vienen activos; se ajustan en **TizenTube Settings**.

> No existe ningún **módulo de Magisk** que bloquee anuncios dentro del YouTube **oficial**, y **ReVanced** no tiene soporte real para TV/control remoto. TizenTube Cobalt es la solución limpia.

---

## 10. Instalar tus propias apps

Instalá los APK que vos quieras (descargados de fuentes oficiales/confiables):

```bash
adb install -r MIAPP.apk
```

Buenas opciones libres para TV: **VLC** (video), **LocalSend** (enviar archivos entre dispositivos), **Downloader** (de AFTVnews, para sideload desde el equipo).

> Esta guía **no incluye** apps de streaming de dudosa legalidad ni listas de pago. Instalá el contenido que tengas derecho a usar.

---

## 11. Limpieza de memoria y caché

```bash
# liberar caché de apps y RAM (requiere root)
adb shell su -c "pm trim-caches 999999999k"
adb shell su -c "sync; echo 3 > /proc/sys/vm/drop_caches"
adb shell su -c "am kill-all"
```

---

## 12. Mantener la guía actualizada

Esta guía se mantiene viva. Cuando una app, un repo o un método cambie:

- Abrí un **Issue** describiendo el cambio (versión, equipo, build).
- O mandá un **Pull Request** editando este README.
- Indicá siempre **modelo exacto** (onn 4K / 4K Pro), **versión de Android** y **build**.

---

## 13. Colaboraciones

¡Se agradecen! Para colaborar:

1. Hacé un **fork** de este repositorio.
2. Creá una rama: `git checkout -b mejora/mi-aporte`.
3. Hacé tus cambios con *commits* claros (Conventional Commits).
4. Abrí un **Pull Request** explicando qué probaste y en qué equipo/build.

Reportes de errores y confirmaciones de "me funcionó en el build X" también suman: abrí un Issue.

---

## 14. Créditos

Esta guía se apoya en el trabajo de la comunidad:

- [Magisk](https://github.com/topjohnwu/Magisk) — root systemless (topjohnwu).
- [StevenBlack/hosts](https://github.com/StevenBlack/hosts) — listas de bloqueo.
- [StevenBlock](https://github.com/mikropsoft/StevenBlock) — módulo Magisk de hosts.
- [AdGuard DNS](https://adguard-dns.io/) — DNS con bloqueo.
- [GenTV](https://github.com/Elaine-Lynn/GenTV) — launcher libre para Android TV.
- [TizenTube Cobalt](https://github.com/reisxd/TizenTubeCobalt) — YouTube sin anuncios (reisxd).

---

## 15. Licencia

[MIT](LICENSE). Guía provista "tal cual", sin garantías. Úsala bajo tu propia responsabilidad.
