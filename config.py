import os

from pathlib import Path as path

BASE_DIR = path(__file__).resolve().parent

def load_env(path):
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8", errors=None).splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=",1)
        os.environ.setdefault(key.strip(),value.strip('"').strip("'"))

load_env(BASE_DIR / ".env")
HOST = os.getenv("APP_HOST", "127.0.0.1")
PORT = int(os.getenv("APP_PORT","8000"))
DB_PATH = BASE_DIR / os.getenv("DB_NAME","app.db")
# TEMPLAETE_DIR = BASE_DIR / "templates"
TEMPLATE_DIR = BASE_DIR / "templates"