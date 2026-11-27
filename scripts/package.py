"""Empaqueta el mismo repositorio para cada variante sin duplicar carpetas."""
import argparse
import json
import os
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
EXCLUDE_DIRS = {".git", ".venv", "venv", "dist", "staticfiles", "__pycache__", ".pytest_cache", ".idea", ".vscode"}
EXCLUDE_FILES = {"db.sqlite3", ".env", ".DS_Store"}


def build_archive(variant):
    output_dir = ROOT / "dist"
    output_dir.mkdir(exist_ok=True)
    output = output_dir / f"TechLab-PCBuilder-{variant}.zip"
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for file in sorted(ROOT.rglob("*")):
            if not file.is_file() or any(part in EXCLUDE_DIRS for part in file.relative_to(ROOT).parts):
                continue
            if file.name in EXCLUDE_FILES or file.suffix in {".pyc", ".pyo", ".sqlite3"}:
                continue
            archive.write(file, f"TechLab_PCBuilder/{file.relative_to(ROOT).as_posix()}")
        archive.writestr(
            "TechLab_PCBuilder/VARIANTE_ARTEFACTO.json",
            json.dumps({"variant": variant, "git_sha": os.getenv("GITHUB_SHA", "local")}, indent=2),
        )
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", choices=["BASIC", "PREMIUM"], required=True)
    arguments = parser.parse_args()
    print(build_archive(arguments.variant))
