import json
from pathlib import Path

def save_orders_json(filename: str, orders: list[dict]) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=4)

def load_orders_json(filename: str) -> list[dict]:
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)

def safe_load_orders(file_path: Path) -> list[dict]:
    if file_path.is_dir():
        raise IsADirectoryError("Expected JSON file, received a directory")
    if not file_path.exists():
        return []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
                orders = json.load(file)
    except json.JSONDecodeError:
        return []
    
    return orders

def prepare_storage(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    json_path = path / "orders.json"
    if not json_path.is_file():
        json_path.write_text("[]")
    return json_path