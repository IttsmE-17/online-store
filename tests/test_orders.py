import pytest
from src.main import get_order_errors, process_orders,save_orders_json, load_orders_json

@pytest.mark.parametrize(
    "order, expected_errors",
    [
        ({"id": "abc", "category": "books", "price": 100},
         {"id": ["Invalid id"]}),

        ({"id": 101, "category": "   ", "price": 100},
         {"category": ["Invalid category"]}),

        ({"id": 102, "category": "electronics", "price": -500},
         {"price": ["Price must be greater than zero"]}),
    ]
)
def test_invalid_orders(order, expected_errors) -> None:
    assert get_order_errors(order) == expected_errors

@pytest.fixture
def valid_order():
    return {"id": 101, "category": "book", "price": 500}

def test_order_errors(valid_order) -> None:
    assert not get_order_errors(valid_order)

def test_invalid_price() -> None:
    order = {"id": 101, "category": "electronics", "price": -4000}
    errors = get_order_errors(order)

    assert "price" in errors
    assert "Price must be greater than zero" in errors["price"]

def test_missing_category() -> None:
    order = {"id": 101, "price": 4000}
    errors = get_order_errors(order)

    assert "category" in errors
    assert "Missing category" in errors["category"]

def test_multiple_order_errors() -> None:
    order = {"id": "abc", "category": "    ", "price": -2500}
    errors = get_order_errors(order)

    assert errors == {"id": ["Invalid id"], "category": ["Invalid category"], "price": ["Price must be greater than zero"]}

def test_process_orders() -> None:
    orders = [{"id": 101, "category": "electronics", "price": 2500},
              {"id": 102, "category": "books", "price": -500},
              {"id": 103, "category": "furniture", "price": 6500}]
    result = process_orders(orders)

    assert len(result["valid_orders"]) == 2
    assert len(result["invalid_orders"]) == 1

    assert result["valid_orders"][0]["id"] == 101
    assert result["valid_orders"][1]["id"] == 103
    assert result["invalid_orders"][0]["order"]["id"] == 102

    assert "Price must be greater than zero" in result["invalid_orders"][0]["errors"]["price"]

# json tests
@pytest.fixture
def json_test_file() -> str:
    orders = [
    {"id": 101, "category": "electronics", "price": 25000},
    {"id": 102, "category": "books", "price": 1500},
    {"id": 103, "category": "clothes", "price": 4000}
    ]
    save_orders_json("json_test_file.json", orders)
    return "json_test_file.json"

def test_load_json(json_test_file) -> None:
    expected_orders = [
        {'id': 101, 'category': 'electronics', 'price': 25000},
        {'id': 102, 'category': 'books', 'price': 1500},
        {'id': 103, 'category': 'clothes', 'price': 4000}
        ]
    
    loaded_orders = load_orders_json(json_test_file)
    assert loaded_orders == expected_orders

def test_nested_orders() -> None:
    expected_orders = [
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
    loaded_orders = load_orders_json("nested_orders.json")
    assert loaded_orders == expected_orders
