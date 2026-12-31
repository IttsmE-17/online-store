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

orders = [
    {"id": "101", "category": "electronics", "price": 2500},
    {"id": 102, "category": "books", "price": -1500},
    {"id": 103, "category": "electronics", "price": 8000}
]

def get_orders_summary(orders: list[dict]) -> dict:
    if not orders:
        return "Orders list is empty"
    
    categories = {}
    revenue = 0
    for order in orders:
        error = get_order_errors(order)
        if error:
            return error

        category = order.get("category", "")
        categories[category] = categories.get(category, 0) + 1

        revenue += order["price"]

    return {
        "total_orders": len(orders),
        "total_revenue": revenue,
        "average_price": revenue / len(orders),
        "categories": categories
    }

print(get_orders_summary(orders))