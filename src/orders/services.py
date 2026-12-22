from src.orders.validations import get_order_errors, validate_order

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