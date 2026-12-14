#!/usr/bin/env python3
"""Lanceur multiplateforme (Windows / macOS / Linux).

Usage :  python run.py minichat | search | semantic
Prépare tout automatiquement (venv Python, pip install, npm install),
puis démarre backend (:8000) + frontend (:3000). Ctrl+C arrête les deux.
"""
import os, shutil, subprocess, sys, time, webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECTS = {
    "minichat": ("minichat_v0", True),
    "search": ("search_v0", True),
    "semantic": ("semantic_chunking", False),
}  # nom -> (dossier, nécessite GOOGLE_API_KEY)
WIN = os.name == "nt"


def die(msg):
    print(f"\n[ERREUR] {msg}")
    sys.exit(1)


def run(cmd, cwd, **kw):
    print(f"$ {' '.join(map(str, cmd))}   ({cwd.name})")
    if subprocess.run(cmd, cwd=cwd, shell=WIN, **kw).returncode != 0:
        die(f"Commande échouée : {' '.join(map(str, cmd))}")


def load_env_key(backend: Path):
    env = backend / ".env"
    if not env.exists():
        example = backend / ".env.example"
        shutil.copy(example, env)
        die(f"Fichier {env} créé. Ouvre-le, mets ta GOOGLE_API_KEY "
            "(https://aistudio.google.com/apikey) puis relance.")
    txt = env.read_text(encoding="utf-8")
    if "colle_ta_cle_ici" in txt or "GOOGLE_API_KEY=" not in txt:
        die(f"Renseigne GOOGLE_API_KEY dans {env} puis relance.")


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in PROJECTS:
        die("Usage : python run.py minichat | search | semantic")
    folder, needs_key = PROJECTS[sys.argv[1]]
    backend, frontend = ROOT / folder / "backend", ROOT / folder / "frontend"
    if sys.version_info < (3, 10):
        die("Python 3.10+ requis.")
    if not shutil.which("node") or not shutil.which("npm"):
        die("Node.js 20+ requis : https://nodejs.org")
    if needs_key:
        load_env_key(backend)

    # --- Backend : venv + dépendances (une seule fois, relancé si requirements change)
    venv = backend / ".venv"
    py = venv / ("Scripts/python.exe" if WIN else "bin/python")
    stamp = venv / ".installed"
    req = backend / "requirements.txt"
    if not py.exists():
        run([sys.executable, "-m", "venv", str(venv)], backend)
    if not stamp.exists() or stamp.stat().st_mtime < req.stat().st_mtime:
        run([str(py), "-m", "pip", "install", "-r", "requirements.txt"], backend)
        stamp.touch()

    # --- Frontend
    if not (frontend / "node_modules").exists():
        run(["npm", "install"], frontend)

    procs = []
    try:
        print("\n>> Backend  : http://127.0.0.1:8000  (docs : /docs)")
        procs.append(subprocess.Popen(
            [str(py), "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"],
            cwd=backend))
        print(">> Frontend : http://localhost:3000")
        procs.append(subprocess.Popen(
            ["npm", "run", "dev", "--", "--port", "3000"], cwd=frontend, shell=WIN))
        time.sleep(6)
        webbrowser.open("http://localhost:3000")
        print("\nCtrl+C pour tout arrêter.\n")
        while all(p.poll() is None for p in procs):
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        for p in procs:
            if p.poll() is None:
                p.terminate()
        print("Arrêté.")


if __name__ == "__main__":
    main()
