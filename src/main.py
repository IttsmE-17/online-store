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

save_orders(orders)