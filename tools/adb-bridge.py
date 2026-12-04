#!/usr/bin/env python3
"""
Relay TCP local para ADB inalámbrico del onn 4K / 4K Pro.

Expone una dirección ESTABLE en 127.0.0.1:15555 y reenvía todo al equipo,
aunque el puerto ADB del equipo cambie en cada reinicio. Así los scripts
y agentes usan siempre `127.0.0.1:15555` y no persiguen el puerto.

Uso:
    ONN_IP=192.168.1.50 ONN_PORT=37251 python3 adb-bridge.py
    # o por argumentos:
    python3 adb-bridge.py 192.168.1.50 37251 [puerto_local]

Luego:
    export ANDROID_SERIAL=127.0.0.1:15555
    adb connect 127.0.0.1:15555
"""
import os
import socket
import sys
import threading

LOCAL_HOST = "127.0.0.1"


def pipe(src: socket.socket, dst: socket.socket) -> None:
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except OSError:
        pass
    finally:
        for s in (src, dst):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass


def handle(client: socket.socket, target: tuple[str, int]) -> None:
    try:
        upstream = socket.create_connection(target)
    except OSError as exc:
        print(f"[bridge] no se pudo conectar a {target}: {exc}", file=sys.stderr)
        client.close()
        return
    threading.Thread(target=pipe, args=(client, upstream), daemon=True).start()
    threading.Thread(target=pipe, args=(upstream, client), daemon=True).start()


def main() -> None:
    ip = os.environ.get("ONN_IP") or (sys.argv[1] if len(sys.argv) > 1 else "")
    port = os.environ.get("ONN_PORT") or (sys.argv[2] if len(sys.argv) > 2 else "")
    local_port = int(sys.argv[3]) if len(sys.argv) > 3 else 15555
    if not ip or not port:
        sys.exit("Faltan datos. Uso: ONN_IP=<ip> ONN_PORT=<puerto> python3 adb-bridge.py")
    target = (ip, int(port))

    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((LOCAL_HOST, local_port))
    srv.listen(16)
    print(f"[bridge] {LOCAL_HOST}:{local_port} -> {target[0]}:{target[1]}")
    try:
        while True:
            client, _ = srv.accept()
            handle(client, target)
    except KeyboardInterrupt:
        print("\n[bridge] saliendo")
    finally:
        srv.close()


if __name__ == "__main__":
    main()
