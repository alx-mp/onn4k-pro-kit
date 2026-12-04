#!/usr/bin/env bash
# Captura la pantalla del onn y, opcionalmente, envía teclas antes de capturar.
# Útil para operar la UI "a ciegas" verificando un paso por captura.
#
# Uso:
#   ./screenshot.sh                 # solo captura -> ./tv.png
#   OUT=/ruta/x.png ./screenshot.sh # elegir salida
#   ./screenshot.sh 20 22 23 66     # envía keyevents (DPAD_UP/LEFT/RIGHT/ENTER...) y captura
#
# Teclas útiles: 19=UP 20=DOWN 21=LEFT 22=RIGHT 23=CENTER 66=ENTER 4=BACK 3=HOME
set -euo pipefail
OUT="${OUT:-./tv.png}"

for key in "$@"; do
  adb shell input keyevent "$key"
  sleep 0.4
done

adb exec-out screencap -p > "$OUT"
echo "captura: $OUT"
