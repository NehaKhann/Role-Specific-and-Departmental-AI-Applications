"""Run the Day 4 website and API on Windows loopback only."""
from contextlib import ExitStack
from pathlib import Path
import socket
import subprocess
import sys
import time


def main():
    root=Path(__file__).resolve().parent
    ports=(3104,8104)
    for port in ports:
        with socket.socket() as sock:
            try:
                sock.bind(("127.0.0.1",port))
            except OSError:
                raise SystemExit(f"Port {port} is already occupied. Stop only the process you previously started for FinGuard.")
    services=[
        [sys.executable,"-m","uvicorn","app:app","--host","127.0.0.1","--port","8104"],
        [sys.executable,"-m","http.server","3104","--bind","127.0.0.1","--directory","web"],
    ]
    with ExitStack() as cleanup:
        processes=[]
        for service in services:
            proc=subprocess.Popen(service,cwd=root)
            cleanup.callback(stop,proc)
            processes.append(proc)
        print("Website: http://127.0.0.1:3104 | API docs: http://127.0.0.1:8104/docs",flush=True)
        try:
            while all(p.poll() is None for p in processes):
                time.sleep(.5)
        except KeyboardInterrupt:
            return
        raise SystemExit("A FinGuard service exited. Review its log above.")


def stop(proc):
    if proc.poll() is None:
        proc.terminate()
        proc.wait(timeout=10)


if __name__=="__main__":
    main()
