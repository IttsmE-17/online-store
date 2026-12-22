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