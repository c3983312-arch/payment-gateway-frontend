# backend/app/database.py
# Simples helpers para ler/gravar JSON (dev)
import json
from pathlib import Path

USERS_FILE = Path(__file__).parent / "data" / "users.json"
USERS_FILE.parent.mkdir(parents=True, exist_ok=True)
if not USERS_FILE.exists():
    USERS_FILE.write_text("[]")

def load_users():
    try:
        return json.loads(USERS_FILE.read_text())
    except Exception:
        return []

def save_users(users):
    USERS_FILE.write_text(json.dumps(users, indent=2, ensure_ascii=False))
