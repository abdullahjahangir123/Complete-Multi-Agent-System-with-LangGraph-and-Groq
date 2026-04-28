import json
from pathlib import Path


def load_company_info():
    config_path = Path(__file__).resolve().parents[2] / "data" / "company_info.json"
    if not config_path.exists():
        raise FileNotFoundError(f"Missing company info file at {config_path}")

    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)
