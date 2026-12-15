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

def validate_order(order: dict) -> bool:
    if ("id" not in order) or ("category" not in order) or ("price" not in order):
        return False
    
    order_id = order.get("id")
    category = order.get("category")
    price = order.get("price")

    if (type(order_id) is not int) or (type(category) is not str) or not category.strip() or (type(price) not in (int, float)) or price <= 0:
        return False
    
    return True

def validate_list_order(orders: list[dict]) -> bool:
    for order in orders:
        if not validate_order(order):
            return False
    return True

def find_invalid_orders(orders: list[dict]) -> list[dict]:
    invalid_orders = []
    for order in orders:
        if not validate_order(order):
            invalid_orders.append(order)
    return invalid_orders

for order in orders:
    print(validate_order(order))

print(f"orders: {validate_list_order(orders)}")
print(f"valid_orders: {validate_list_order(valid_orders)}")

print(f"invalid_orders: {find_invalid_orders(orders)}")