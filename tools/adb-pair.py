#!/usr/bin/env python3
"""
Vincula y conecta el onn 4K / 4K Pro por ADB inalámbrico.

En el equipo: Opciones de desarrollador -> Depuración inalámbrica ->
"Vincular dispositivo con código". Muestra IP:PUERTO_VINCULACION y un
código de 6 dígitos. El PUERTO de conexión es OTRO (aparece en la
pantalla principal de Depuración inalámbrica) y cambia en cada reinicio.

Uso:
    python3 adb-pair.py <ip> <puerto_vinculacion> <codigo> <puerto_conexion>

Ejemplo:
    python3 adb-pair.py 192.168.1.50 37125 482913 39557
"""
import subprocess
import sys


def run(*args: str) -> int:
    print("+", " ".join(args))
    return subprocess.run(args).returncode


def main() -> None:
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    ip, pair_port, code, conn_port = sys.argv[1:5]

    # adb pair pide el código por stdin
    print(f"+ adb pair {ip}:{pair_port}")
    subprocess.run(["adb", "pair", f"{ip}:{pair_port}"], input=f"{code}\n", text=True)

    if run("adb", "connect", f"{ip}:{conn_port}") != 0:
        sys.exit("No se pudo conectar. Revisá el puerto de conexión (cambia en cada reinicio).")

    run("adb", "devices")
    print(f"\nListo. Exportá:  export ANDROID_SERIAL={ip}:{conn_port}")
    print("Consejo: usá adb-bridge.py para una dirección estable 127.0.0.1:15555.")


if __name__ == "__main__":
    main()
