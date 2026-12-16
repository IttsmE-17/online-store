import pytest
from src.main import *

def test_order_errors() -> None:
    order = {"id": 101, "category": "electronics", "price": 25000}
    assert not get_order_errors(order)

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