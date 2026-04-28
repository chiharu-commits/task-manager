import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "tasks.json"
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

def load() -> list[dict]:
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []

def save(tasks: list[dict]) -> None:
    tmp = DATA_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(DATA_FILE)
