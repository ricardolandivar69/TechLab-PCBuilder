"""Ejecuta check y tests de Django para BASIC y PREMIUM en procesos separados."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for variant in ("BASIC", "PREMIUM"):
    env = {**os.environ, "PCBUILDER_VARIANT": variant, "DJANGO_DEBUG": "1"}
    print(f"\n=== VARIANTE {variant} ===", flush=True)
    for args in (("manage.py", "check"), ("manage.py", "test")):
        proc = subprocess.run([sys.executable, *args], cwd=ROOT, env=env, check=False)
        if proc.returncode:
            print(f"ERROR en {variant}: {' '.join(args)} (exit {proc.returncode})")
            sys.exit(proc.returncode)
print("\nVerificacion de las dos variantes finalizada correctamente.")
