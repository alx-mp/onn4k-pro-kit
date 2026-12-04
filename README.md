# onn4k-pro-kit

**Runbook (apto para agentes de IA) para liberar, rootear, limpiar y personalizar el onn. 4K Pro (Android TV / Google TV), todo desde la computadora.**
*Agent-grade runbook to unlock, root, debloat, ad-block and customize the Walmart onn 4K Pro, entirely from a PC.*

> **Modelo soportado: onn. 4K Pro 2024 (`jarvis`/`SNA`).** El modelo nuevo **2026 no está cubierto acá**; tiene su propia guía: <https://github.com/openensemble/onn-4k-pro-2026-unlock-root>.

> Guía directa: el proceso real en orden, con los comandos exactos y una sección de errores ya cometidos para no repetirlos.

**Keywords:** onn 4k pro, onn 4k root, onn 4k unlock bootloader, android tv root, magisk android tv, adblock android tv, youtube sin anuncios android tv, tizentube, debloat android tv, google tv root, agent runbook.

---

## Cómo usar esta guía (para agentes de IA y humanos)

- **Convención de marcadores:** los datos propios de cada equipo/red van entre `< >` y **debes reemplazarlos**:
  `<IP_EQUIPO>`, `<PUERTO_VINCULACION>`, `<CODIGO_6_DIGITOS>`, `<PUERTO_CONEXION>`, `<BUILD>`, `<PAQUETE>`.
- **Nunca** pongas en un repo público IPs, MAC, SSID, contraseñas de Wi‑Fi, códigos de vinculación ni seriales. Son datos sensibles.
- **Regla de oro del agente:** después de cada paso, **verifica** con el comando de comprobación que se indica antes de avanzar. No asumas; comprobá.
- **Idempotencia:** casi todos los pasos se pueden repetir sin romper nada. Si algo falla, releé la sección [Errores ya cometidos](#errores-ya-cometidos-leé-esto).
- **¿Hace falta USB?** Solo en la **Fase 1 (desbloqueo)**, que usa un **pendrive** como mecanismo de arranque de la secuencia. **Todo lo demás es ADB inalámbrico.**

---

## ⚠️ Advertencia

- Anula la **garantía** y puede **brickear** el equipo. Entendé cada comando antes de correrlo.
- El desbloqueo del bootloader hace **factory reset** (borra todo).
- Es para **tu propio equipo**. Cada quien instala el software que decida y del que tenga derecho.

---

## Índice

- [Probado en (equipo y versiones reales)](#probado-en-equipo-y-versiones-reales)
- [Bloqueo de región en el primer arranque](#bloqueo-de-región-en-el-primer-arranque)
0. [Requisitos y materiales](#fase-0--requisitos-y-materiales)
1. [Fase 1 — Desbloqueo del bootloader (con USB)](#fase-1--desbloqueo-del-bootloader-con-usb)
2. [Fase 2 — Conexión inalámbrica estable (ADB)](#fase-2--conexión-inalámbrica-estable-adb)
3. [Fase 3 — Root con Magisk (boot.img)](#fase-3--root-con-magisk-bootimg)
4. [Fase 4 — Bloquear actualizaciones OTA](#fase-4--bloquear-actualizaciones-ota)
5. [Fase 5 — Bloqueo de publicidad a nivel de sistema](#fase-5--bloqueo-de-publicidad-a-nivel-de-sistema)
6. [Fase 6 — Debloat](#fase-6--debloat)
7. [Fase 7 — Launcher GenTV](#fase-7--launcher-gentv)
8. [Fase 8 — YouTube sin anuncios (TizenTube)](#fase-8--youtube-sin-anuncios-tizentube)
9. [Fase 9 — Limpieza final](#fase-9--limpieza-final)
10. [Errores ya cometidos (leé esto)](#errores-ya-cometidos-leé-esto)
11. [Herramientas incluidas](#herramientas-incluidas)
12. [Fuentes y descargas](#fuentes-y-descargas)
13. [Créditos / las personas](#créditos--las-personas)
14. [Colaboraciones y mantenimiento](#colaboraciones-y-mantenimiento)
15. [Licencia](#licencia)

---

## Probado en (equipo y versiones reales)

<p align="center"><img src="assets/device-label.png" width="520" alt="Etiqueta inferior del equipo: onn. 4K Pro Streaming Device, Google TV (número de serie oculto)"></p>

Datos medidos sobre el equipo real:

| Dato | Valor |
| --- | --- |
| Equipo | **onn. Streaming Device 4K Pro** — modelo **2024** (nombre interno `jarvis` / `SNA`) |
| ⚠️ Modelo | Es el **modelo anterior (2024)**. El **nuevo modelo 2026 NO** está soportado ni probado; no uses estos pasos ahí. |
| Android TV OS | **14** (`first_api_level` 31) |
| Arquitectura | **armeabi-v7a (32 bits)** → siempre APK `arm` / `armeabi-v7a` |
| RAM | ≈ **3 GB** (2.8 GiB reportados, medido) |
| Almacenamiento | partición de datos ≈ **22 GB** (medido) |
| Build de fábrica | `URO4.260304.011.B1` (incremental **15051976**), parche 2026-03-01 |
| Build tras OTA | `URO4.260304.092` (incremental **16202347**), parche 2026-09-01 |
| Fingerprint | `onn/jarvis/SNA:14/URO4.260304.011.B1/15051976:user/release-keys` |
| Bootloader | `01.01.260304.175641` |
| Root | **Magisk 30.7** (30700) |
| ADB / platform-tools | **37.0.1** |
| Computadora (host) | **Fedora Linux 45** (kernel 7.3.x, x86_64) — sirve cualquier SO con `adb`/`fastboot` |
| Fechas | desbloqueo/root verificado en **2026**; personalización en **diciembre 2026** |

**Software instalado (versiones usadas):**

| App | Versión | Para qué |
| --- | --- | --- |
| Magisk | 30.7 | root |
| GenTV | 3.7.25 (code 47) | launcher |
| TizenTube Cobalt | 2.0.3 (`cobalt-arm.apk`) | YouTube sin anuncios |
| M3UAndroid | 1.15.0 | IPTV |
| VLC | 3.7.1 | video |
| LocalSend | 1.19.0 | transferencia de archivos |
| StevenBlack hosts | lista + módulo Magisk | adblock de sistema |

> El **desbloqueo y root** de este modelo (2024, jarvis/SNA) están documentados y probados por el proyecto de referencia **[openensemble/onn-4k-pro-unlock-root](https://github.com/openensemble/onn-4k-pro-unlock-root)** (de otra persona). Esta guía **enlaza y acredita** esa parte; el resto (conexión, adblock, debloat, launcher, YouTube, limpieza) es lo que configuramos nosotros.

---

## Bloqueo de región en el primer arranque

El onn. 4K Pro solo se habilita en **EE. UU. y Puerto Rico**, y **corta el setup si detecta una VPN**. Fuera de esa región aparece esto:

<p align="center"><img src="assets/region-vpn-block.png" width="420" alt="Pantalla del onn: Se detectó una región o VPN no compatible"></p>

Cómo lo pasamos: dar internet por una red que ya presente una **IP de EE. UU. aguas arriba**, con la VPN en el **router o extensor**, no como app de VPN dentro del onn. Así el equipo ve una conexión normal de EE. UU. y no marca VPN. Con la VPN activada dentro del onn, el setup se detiene en esa pantalla.

---

## Fase 0 — Requisitos y materiales

- Reproductor **onn. 4K Pro 2024** (`jarvis`/`SNA`), Android 14 — el equipo probado (ver [Probado en](#probado-en-equipo-y-versiones-reales)). El modelo 2026 no está cubierto.
- **Computadora** (Linux/macOS/Windows) con **ADB** y **fastboot** (`platform-tools`).
- Un **pendrive USB** (solo para la Fase 1).
- El **boot.img del build EXACTO** de tu equipo (ver Fase 3 y [Fuentes](#fuentes-y-descargas)).
- Computadora y reproductor en la **misma red Wi‑Fi**.

```bash
adb version && fastboot --version        # comprobación
```

> **ABI del equipo (clave para elegir APKs):**
> ```bash
> adb shell getprop ro.product.cpu.abi
> # armeabi-v7a = 32 bits  |  arm64-v8a = 64 bits
> ```
> El onn 4K Pro de esta guía reporta **armeabi-v7a (32 bits)**: usá siempre los APK `armeabi-v7a`/`arm`.

---

## Fase 1 — Desbloqueo del bootloader (con USB)

> El desbloqueo **borra todo** (factory reset). Es el único momento que usa **pendrive**.

**Equipo probado:** onn. 4K Pro **2024** (`jarvis`/`SNA`), Android 14, build `URO4.260304.011.B1` (15051976). **El modelo 2026 NO está soportado.**

El onn 4K Pro (2024) no acepta `fastboot flashing unlock` directo: el desbloqueo se dispara con una **secuencia de arranque desde un pendrive** (imágenes "gate" de un solo uso) y se confirma leyendo el estado de *verified boot*. El método, las imágenes del kit USB y el `boot.img` stock están documentados y probados por el proyecto de referencia (de otra persona, ya público):

👉 **openensemble/onn-4k-pro-unlock-root** — <https://github.com/openensemble/onn-4k-pro-unlock-root>
Sitio: <https://openensemble.github.io/onn-4k-pro-unlock-root/> · Modelo 2026 (aparte): <https://github.com/openensemble/onn-4k-pro-2026-unlock-root>

> ℹ️ **No re-alojamos aquí el firmware OEM ni el exploit.** Pertenecen a ese proyecto y ya son públicos allí. Seguí sus pasos y verificaciones para TU build; el `boot.img` se parchea en tu propio equipo (Fase 3). Esta guía solo **enlaza y acredita**.

Flujo (resumen; imágenes y comandos exactos en el proyecto de referencia):

1. Preparar el pendrive con las imágenes del kit de lectura/desbloqueo.
2. Insertarlo y arrancar el equipo para que lea el "gate".
3. Leer el estado de bloqueo (bloqueado).
4. Ejecutar el desbloqueo y **confirmar en pantalla** con el control → factory reset.
5. Verificar que quedó desbloqueado:

```bash
adb shell getprop ro.boot.vbmeta.device_state   # -> unlocked
adb shell getprop ro.boot.verifiedbootstate      # -> orange
```

El desbloqueo pasa por una pantalla de recovery con la opción de *factory data reset* (acá, build `16202347` en `jarvis`/`SNA`):

<p align="center"><img src="assets/recovery-factory-reset.png" width="640" alt="Recovery del onn mostrando factory data reset, build 16202347"></p>

---

## Fase 2 — Conexión inalámbrica estable (ADB)

A partir de acá, **todo es inalámbrico**. El puerto de conexión **cambia en cada reinicio** y la vinculación **no sobrevive al reinicio**, así que conviene automatizar.

### 2.1 Vincular y conectar

1. En el equipo: **Ajustes → Sistema → Acerca de** → 7 toques en **Compilación de Android TV OS** (activa Opciones de desarrollador).
2. **Opciones de desarrollador → Depuración inalámbrica → Vincular dispositivo con código**. Muestra `<IP_EQUIPO>:<PUERTO_VINCULACION>` y `<CODIGO_6_DIGITOS>`.
3. En la PC:

```bash
adb pair <IP_EQUIPO>:<PUERTO_VINCULACION>     # pedirá <CODIGO_6_DIGITOS>
adb connect <IP_EQUIPO>:<PUERTO_CONEXION>     # ¡el puerto de conexión es OTRO!
adb devices                                   # debe decir "device"
export ANDROID_SERIAL=<IP_EQUIPO>:<PUERTO_CONEXION>
```

La pantalla de *Depuración inalámbrica* muestra la IP:puerto y el nombre del dispositivo (acá tapados):

<p align="center"><img src="assets/wireless-debugging.png" width="380" alt="Pantalla de Depuración inalámbrica del onn con IP y nombre ocultos"></p>

### 2.2 Puente TCP estable (recomendado para agentes)

Para no perseguir el puerto en cada reinicio, levantá un **relay local** en `127.0.0.1:15555` que reenvía al equipo, y usá siempre esa dirección fija. Ver [`tools/adb-bridge.py`](tools/adb-bridge.py) y [`tools/adb-pair.py`](tools/adb-pair.py).

```bash
# el relay lee el puerto actual del equipo de un archivo y expone 127.0.0.1:15555
python3 tools/adb-bridge.py &
export ANDROID_SERIAL=127.0.0.1:15555
```

> **Helper de capturas** (para operar la TV "a ciegas" verificando cada paso): [`tools/screenshot.sh`](tools/screenshot.sh) envía teclas y baja un screenshot. Útil para navegar la UI de un paso por vez.

---

## Fase 3 — Root con Magisk (boot.img)

Root *systemless* por **parcheo del boot.img** (no toca `/system`).

1. Instalá **Magisk** (APK oficial): <https://github.com/topjohnwu/Magisk/releases>
2. Conseguí el **boot.img del build EXACTO** de tu equipo (mismo `ro.build.*`). El `boot.img` stock sale de la **OTA oficial de Google** de ese build; el [proyecto de referencia](https://github.com/openensemble/onn-4k-pro-unlock-root) documenta las URLs de OTA y los **SHA-256** esperados. Verificá tu build:

```bash
adb shell getprop ro.build.fingerprint
# equipo probado: onn/jarvis/SNA:14/URO4.260304.011.B1/15051976:user/release-keys
```

3. Copiá el `boot.img` al equipo, abrí Magisk → **Instalar → Seleccionar y parchear un archivo** → elegí `boot.img`. Genera `magisk_patched-<BUILD>.img`.
4. Flasheá desde la PC:

```bash
adb pull /sdcard/Download/magisk_patched-<BUILD>.img ./
adb reboot bootloader
fastboot flash boot ./magisk_patched-<BUILD>.img
fastboot reboot
```

5. Comprobá root:

```bash
adb shell su -c "id"     # uid=0(root)
```

> En algunos builds `su` no está en el PATH (ruta tipo `/debug_ramdisk/su`). Concedé superusuario a **Shell** en Magisk → **Superusuario** la primera vez. **No reinicies** cuando Magisk pida "configuración adicional/reiniciar" durante el flujo si estás con root temporal: perderías el root.

---

## Fase 4 — Bloquear actualizaciones OTA

```bash
# deshabilitar updater y descarga automática (root)
adb shell su -c "settings put global ota_disable_automatic_update 1"
# además: un módulo Magisk puede 'pausar' la OTA (ver tu build)
```

> **Nunca** apliques una OTA completa después de rootear. Revisá el estado antes de cualquier actualización.

---

## Fase 5 — Bloqueo de publicidad a nivel de sistema

Dos capas:

**a) Módulo Magisk de hosts (StevenBlack):**

1. Magisk → Ajustes → **Hosts systemless** = ON.
2. Instalá el módulo: <https://github.com/mikropsoft/StevenBlock> (lista <https://github.com/StevenBlack/hosts>).
3. Verificá:
```bash
adb shell su -c "wc -l /system/etc/hosts"   # miles de líneas = activo
```

**b) DNS privado AdGuard:** Ajustes → Red → **DNS privado** → `dns.adguard-dns.com`.

> ⚠️ Ni hosts ni DNS bloquean los anuncios **dentro de YouTube** (mismo dominio video/ads). Para eso, Fase 8.

---

## Fase 6 — Debloat

```bash
adb shell pm list packages -3                        # apps de usuario
adb shell pm uninstall --user 0 <PAQUETE>            # quitar solo para user 0 (reversible)
adb shell cmd package install-existing <PAQUETE>     # revertir
```

> Quitá solo lo que reconozcas. Para apps de sistema persistentes, un módulo Magisk con `.replace` también sirve.

---

## Fase 7 — Launcher GenTV

Launcher libre (MIT), limpio, en español. Repo: <https://github.com/Elaine-Lynn/GenTV> · versión usada: **3.7.25 (code 47)**.

```bash
adb install -r gentv-tv-v3.7.25-code47.apk     # descargá el APK de la release oficial
adb shell cmd package set-home-activity com.gentv.tv/.MainActivity
```

Apariencia en **Centro de control → Ajustes de GenTV**: iconos **circulares**, apps por fila, espaciado, **opacidad de la barra del dock** (la UI permite 30/50/70/100 %; con root se puede poner `dock_opacity=0` en `launcher_settings.xml` para que la barra sea invisible).

### Orden del dock
Se arma **desde la UI** (apuntás icono → botón menú → *Sustituir por otra app* / *Mover*). **Editarlo por archivo NO es confiable: GenTV revierte el dock a los valores por defecto.** Lo hecho por UI sí persiste.

### Fondo animado propio (root)
GenTV lee los fondos de su **catálogo de galería**. Para un MP4 propio hay que, además de copiar el video a `files/user_wallpapers/user_video_<uuid>.mp4` (+ `.preview.jpg`) y registrarlo en `wallpaper_downloads_imported.xml` y `wallpaper_downloads.xml`, **agregar el item a `wallpaper-gallery-catalog.json`** (imprescindible) y activarlo en `launcher_settings.xml` (`bundled_wallpaper` + `wallpaper_active_catalog_id`). Ver [`tools/gentv-wallpaper.md`](tools/gentv-wallpaper.md).
Videos gratis: [Pexels](https://pexels.com/videos) · [Pixabay](https://pixabay.com/videos) · [Mixkit](https://mixkit.co/free-stock-video) · [Coverr](https://coverr.co).

> **Iconos personalizados del dock:** GenTV **no** lo permite — su catálogo de iconos (`index.json`) es de su nube y se reescribe en cada sync. No pierdas tiempo ahí.

---

## Fase 8 — YouTube sin anuncios (TizenTube)

**TizenTube Cobalt**: YouTube con la **interfaz oficial** (motor Cobalt), **sin anuncios + SponsorBlock + DeArrow**, sin root. Repo: <https://github.com/reisxd/TizenTubeCobalt>

```bash
adb shell getprop ro.product.cpu.abi      # arm -> cobalt-arm.apk ; arm64 -> cobalt-arm64.apk
sha256sum cobalt-arm.apk                   # verificá contra la release oficial
adb install -r cobalt-arm.apk
adb shell monkey -p io.gh.reisxd.tizentube.cobalt -c android.intent.category.LEANBACK_LAUNCHER 1
```

Vinculá tu cuenta con `yt.be/activate`. (No existe módulo Magisk que bloquee ads del YouTube oficial; ReVanced no tiene soporte real para TV.)

---

## Fase 9 — Limpieza final

```bash
adb shell su -c "pm trim-caches 999999999k"
adb shell su -c "sync; echo 3 > /proc/sys/vm/drop_caches"
adb shell su -c "am kill-all"
```

---

## Errores ya cometidos (leé esto)

Lista de tropiezos reales durante el proceso. Evitarlos = ir directo:

1. **El puerto de conexión ADB cambia en cada reinicio** y la vinculación no sobrevive. Usá el puente `127.0.0.1:15555` (Fase 2.2).
2. **Play Protect bloquea instalaciones por ADB** (timeout 90 s al instalar). Desactivá el verificador:
   `adb shell "settings put global verifier_verify_adb_installs 0; settings put global package_verifier_enable 0"`.
3. **La solicitud de root de Magisk queda detrás de la pantalla de vinculación** → "Shell denegado". Concedé superusuario a Shell manualmente en Magisk la primera vez.
4. **No reinicies** cuando Magisk pida "reiniciar para configuración adicional" si estás con root temporal: perdés el root.
5. **Verificá la ABI** antes de instalar cualquier APK. Este equipo es `armeabi-v7a` (32 bits); un APK arm64 no instala/arranca.
6. **El dock de GenTV NO se edita por archivo**: al pushear `desktop-state.json`, GenTV lo revierte a defaults. Usá la UI.
7. **Fondo de GenTV:** si no agregás el item a `wallpaper-gallery-catalog.json`, el video no se renderiza aunque esté todo lo demás.
8. **Iconos de GenTV:** el `index.json` es de la nube y se sobrescribe; no se pueden fijar iconos propios.
9. **Navegación a ciegas por D‑pad:** encadenar muchas teclas abre apps por error o entra a Ajustes del sistema. Hacé **un paso por captura** (`tools/screenshot.sh`).
10. **Hosts/DNS no bloquean anuncios de YouTube** (mismo dominio). Usá TizenTube.
11. **zsh pierde el PATH dentro de `for` grandes** (adb/coreutils "no encontrado"). Usá comandos simples o scripts con `#!/bin/bash`.
12. **Al cambiar apps del dock** (ej. desinstalar una y poner otra), reacomodá por la UI; no por archivo (ver #6).

---

## Herramientas incluidas

En [`tools/`](tools/):

- `adb-bridge.py` — relay TCP `127.0.0.1:15555` → equipo (dirección estable).
- `adb-pair.py` — vincular y detectar el puerto de conexión automáticamente.
- `screenshot.sh` — enviar teclas + bajar screenshot (operar/verificar la UI paso a paso).
- `gentv-wallpaper.md` — método exacto para fondo animado propio en GenTV.

---

## Fuentes y descargas

- Magisk (root): <https://github.com/topjohnwu/Magisk/releases>
- StevenBlack hosts: <https://github.com/StevenBlack/hosts> · módulo: <https://github.com/mikropsoft/StevenBlock>
- AdGuard DNS: <https://adguard-dns.io/>
- GenTV (launcher): <https://github.com/Elaine-Lynn/GenTV>
- TizenTube Cobalt (YouTube sin ads): <https://github.com/reisxd/TizenTubeCobalt>
- Platform tools (adb/fastboot): <https://developer.android.com/tools/releases/platform-tools>
- **Desbloqueo + root + boot.img del onn 4K Pro (2024, jarvis/SNA):** proyecto de referencia <https://github.com/openensemble/onn-4k-pro-unlock-root> (sitio <https://openensemble.github.io/onn-4k-pro-unlock-root/>). El `boot.img` stock proviene de la **OTA oficial de Google** (URLs y hashes documentados ahí). Modelo 2026: <https://github.com/openensemble/onn-4k-pro-2026-unlock-root>.

---

## Créditos / las personas

- **Magisk** — [topjohnwu](https://github.com/topjohnwu)
- **StevenBlack/hosts** — [StevenBlack](https://github.com/StevenBlack)
- **StevenBlock (módulo)** — [mikropsoft](https://github.com/mikropsoft)
- **GenTV** — [Elaine-Lynn](https://github.com/Elaine-Lynn)
- **TizenTube Cobalt** — [reisxd](https://github.com/reisxd)
- **AdGuard DNS** — [AdGuard](https://adguard-dns.io/)
- **Desbloqueo / root / boot.img del onn 4K Pro (2024, jarvis/SNA)** — proyecto de referencia **[openensemble/onn-4k-pro-unlock-root](https://github.com/openensemble/onn-4k-pro-unlock-root)** (de otra persona; enlazado y acreditado, **no** redistribuido aquí). El `boot.img` stock es firmware OEM de Google/Walmart, de la OTA oficial.

---

## Colaboraciones y mantenimiento

Guía viva. Para aportar:

1. Fork → rama `mejora/<lo-tuyo>` → commits claros (Conventional Commits) → **Pull Request** indicando **modelo exacto, versión de Android y build** probados.
2. Reportes "funcionó en el build X" también suman: abrí un **Issue**.

---

## Licencia

[MIT](LICENSE). Guía "tal cual", sin garantías. Úsala bajo tu responsabilidad.
