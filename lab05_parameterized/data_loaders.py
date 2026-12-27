"""Load test cases from files, independent of the current working directory."""
import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def load_json_cases(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return [(case["input"], case["expected"]) for case in json.load(file)]


def _to_bool(text):
    if text not in ("True", "False"):
        raise ValueError(f"Expected 'True' or 'False', got {text!r}")
    return text == "True"


def load_login_cases(filename):
    with open(DATA_DIR / filename, encoding="utf-8", newline="") as file:
        return [
            (row["username"], row["password"], _to_bool(row["valid"]))
            for row in csv.DictReader(file)
        ]
