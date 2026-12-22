orders = [
    {"id": 101, "category": "electronics", "price": 25000},
    {"id": 102, "category": "books", "price": 1500},
    {"id": 103, "category": "clothes", "price": -4000},
    {"id": 104, "category": "books"},
    {"id": 105, "category": "electronics", "price": "8000"},
]

valid_orders = [
    {"id": 101, "category": "electronics", "price": 25000},
    {"id": 102, "category": "books", "price": 1500},
    {"id": 103, "category": "electronics", "price": 12000},
    {"id": 104, "category": "clothes", "price": 4000},
    {"id": 105, "category": "books", "price": 2000},
    {"id": 106, "category": "electronics", "price": 8000},
]

# validating orders

def get_order_errors(order: dict) -> dict:
    errors = {}
    if "id" not in order:
        errors.setdefault("id",[]).append("Missing id")
    if "category" not in order:
        errors.setdefault("category",[]).append("Missing category")
    if "price" not in order:
        errors.setdefault("price",[]).append("Missing price")
    
    order_id = order.get("id")
    category = order.get("category")
    price = order.get("price")

    if "id" in order and type(order_id) is not int:
        errors.setdefault("id",[]).append("Invalid id")
    if "category" in order and (type(category) is not str or not category.strip()):
        errors.setdefault("category",[]).append("Invalid category")
    if "price" in order and type(price) not in (int, float):
        errors.setdefault("price",[]).append("Invalid price")
    if type(price) in (int, float) and price <= 0:
        errors.setdefault("price",[]).append("Price must be greater than zero")

    return errors

def validate_order(order: dict) -> bool:
    return not get_order_errors(order)

def validate_list_order(orders: list[dict]) -> bool:
    for order in orders:
        if not validate_order(order):
            return False
    return True

def process_orders(orders: list[dict]) -> dict:
    result = {
    "valid_orders": [],
    "invalid_orders": []
    }
    for order in orders:
        if not validate_order(order):
            result["invalid_orders"].append({
                "order": order,
                "errors": get_order_errors(order)
            })
        else:
            result["valid_orders"].append(order)

    return result

# work with exceptions

def convert_price(value):
    try:
        price = int(value)
    except ValueError:
        return None
    else:
        return price
    finally:
        print("Conversion attempt finished")

def validate_price(value):
    if type(value) is not int:
        raise ValueError("Price must be an integer")
    
    if value <= 0:
        raise ValueError("Price must be positive")
    
    return value

# working with files
# txtfiles
def read_orders(txtfile: str) -> list[str]:
    with open(txtfile, "r", encoding="utf-8") as file:
        lines = file.readlines()
    return lines

def parse_order(line: str) -> dict:
    order_id, category, price = line.strip().split(",")
    return {
        "id": int(order_id),
        "category": category,
        "price": int(price)
    }

def load_orders(txtfile: str) -> list[dict]:
    orders = []
    lines = read_orders(txtfile)
    for line in lines:
        order = parse_order(line)
        orders.append(order)
    return orders

orders = [
    {"id": 105, "category": "electronics", "price": 25000},
    {"id": 106, "category": "books", "price": 1500},
    {"id": 107, "category": "electronics", "price": 12000}
]

def serialize_orders(orders: list[dict]) -> list[str]:
    serial_orders = []
    for order in orders:
        serial_orders.append(f"{order['id']},{order['category']},{order['price']}\n")
    return serial_orders

def save_order(order: dict) -> None:
    with open("orders.txt", "a", encoding="utf-8") as file:
        line = f"{order['id']},{order['category']},{order['price']}\n"
        file.write(line)

def save_orders(orders: list[dict]) -> None:
    with open("orders.txt", "a", encoding="utf-8") as file:
        file.writelines(serialize_orders(orders))

# csvfiles
import csv

def csv_read(csv_file: str) -> list[str]:
    with open(csv_file, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

def csv_load_orders(csv_file: str) -> list[dict]:
    orders = []
    with open(csv_file, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["id"], row["price"] = int(row["id"]), int(row["price"])
            orders.append(row)
    return orders

orders = [
    {"id": 101, "category": "electronics", "price": 25000},
    {"id": 102, "category": "books", "price": 1500},
    {"id": 103, "category": "clothes", "price": 4000}
]

def save_orders_csv(csv_file: str, orders: list[dict]) -> None:
    field_names = ["id", "category", "price"]
    with open(csv_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(orders)

# JSON
import json
def save_orders_json(filename: str, orders: list[dict]) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=4)


def load_orders_json(filename: str) -> list[dict]:
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)
    
#nested order
orders = [
    {
        "id": 101,
        "customer": {
            "name": "Alex",
            "email": "alex@example.com"
        },
        "items": [
            {"name": "Laptop", "quantity": 1},
            {"name": "Mouse", "quantity": 2}
        ],
        "paid": True
    }
]

# save_orders_json("data/nested_orders.json", orders)
# order = load_orders_json("data/nested_orders.json")
# print(f"{order[0]["customer"]["name"]}\n{order[0]["items"][0]["name"]}, {order[0]["items"][1]["name"]}")

#Pathlib
from pathlib import Path

# path = Path("data") / "orders.json"
# print(path.exists())
# print(path.is_file())
# print(path.is_dir())

# data_path = Path("data/orders/archive")
# data_path.mkdir(parents=True, exist_ok=False)

# file_path = Path("data/orders.json")
# content = file_path.read_text(encoding="utf-8")
# print(content)

def prepare_storage(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    json_path = path / "orders.json"
    if not json_path.is_file():
        json_path.write_text("[]")
    return json_path

def get_storage_info(path: Path) -> dict:
    return {
        "exists": path.exists(),
        "is_file": path.is_file(),
        "is_dir": path.is_dir()
    }
path = Path("data/orders")
file_path = Path("data/orders/orders.json")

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

#import practice
import src.utils as utils

prices = [100, 200, 300, 400]

print(utils.calculate_total(prices))
print(utils.get_average(prices))

# from src.validators.orders import validate_price as val_prc
# from .validators.orders import validate_price as val_prc
from src.validators import validate_price as val_prc

print(val_prc(555))