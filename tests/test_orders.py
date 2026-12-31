import pytest
from src.orders.validations import get_order_errors
from src.orders.services import process_orders, get_orders_summary
from src.storage.json_storage import save_orders_json, load_orders_json, safe_load_orders
from pathlib import Path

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
    save_orders_json("data_test/json_test_file.json", orders)
    return "data_test/json_test_file.json"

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
    loaded_orders = load_orders_json("data_test/nested_orders.json")
    assert loaded_orders == expected_orders

def test_safe_load() -> None:
    expected_orders = [
    {
        "id": 101,
        "category": "electronics",
        "price": 25000
    },
    {
        "id": 102,
        "category": "books",
        "price": 1500
    },
    {
        "id": 103,
        "category": "clothes",
        "price": 4000
    }
    ]
    loaded_orders = safe_load_orders(Path("data/orders/orders.json"))
    assert loaded_orders == expected_orders

def test_isDir_error() -> None:
    with pytest.raises(IsADirectoryError):
        safe_load_orders(Path("data/orders"))

def test_bad_json() -> None:
    expected_orders = []
    loaded_orders = safe_load_orders(Path("data_test/bad.json"))
    assert loaded_orders == expected_orders

def test_nonexisting_json() -> None:
    expected_orders = []
    loaded_orders = safe_load_orders(Path("data/prders/nonexist.json"))
    assert loaded_orders == expected_orders

def test_normal_list() -> None:
    expected = {
        'total_orders': 3,
        'total_revenue': 12000,
        'average_price': 4000.0,
        'categories': {'electronics': 2, 'books': 1}
        }
    orders = [
        {"id": 101, "category": "electronics", "price": 2500},
        {"id": 102, "category": "books", "price": 1500},
        {"id": 103, "category": "electronics", "price": 8000}
        ]

    assert get_orders_summary(orders) == expected

def test_blank_list() -> None:
    orders = []
    assert get_orders_summary(orders) == "Orders list is empty"

def test_list_with_invalid() -> None:
    orders = [
        {"id": 101, "category": "electronics", "price": 2500},
        {"id": 102, "category": "books", "price": -1500},
        {"id": 103, "category": "electronics", "price": 8000}
    ]

    expected = {"price": ["Price must be greater than zero"]}

    assert get_orders_summary(orders) == expected

def test_list_with_multiple_invalid() -> None:
    orders = [
        {"id": 101, "category": "electronics", "price": 2500},
        {"id": 102, "category": "books", "price": -1500},
        {"id": "103", "category": "electronics", "price": 8000}
    ]

    expected = {"price": ["Price must be greater than zero"]}

    assert get_orders_summary(orders) == expected