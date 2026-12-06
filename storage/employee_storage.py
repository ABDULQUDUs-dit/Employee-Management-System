
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "employees.json"


def load_employees():
    if not DATA_FILE.exists():
        return {}

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {}


def save_employees(employees):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4)
