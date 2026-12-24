import json
from datetime import datetime
from pathlib import Path


def save(run_id, name, items):
    folder = Path("outputs") / run_id
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.json").write_text(json.dumps(items, indent=2), encoding="utf-8")


def new_run_id():
    return datetime.now().strftime("%Y%m%d_%H%M%S")