"""Unit tests for the in-memory cart service."""
import pytest

from app.data import get_all_products
from app.models import CartItemInput
from app.services import cart as cart_service


@pytest.fixture(autouse=True)
def _clean_cart():
    cart_service.clear_cart()
    yield
    cart_service.clear_cart()


def _first_product_id() -> str:
    return get_all_products()[0].id


def test_add_item_updates_totals():
    pid = _first_product_id()
    cart = cart_service.add_item(pid, 2)
    assert cart.totalItems == 2
    assert cart.items[0].quantity == 2
    assert cart.totalPrice == round(cart.items[0].price * 2, 2)


def test_add_unknown_product_raises():
    with pytest.raises(KeyError):
        cart_service.add_item("does-not-exist", 1)


def test_set_quantity_to_zero_removes_item():
    pid = _first_product_id()
    cart_service.add_item(pid, 3)
    cart = cart_service.set_quantity(pid, 0)
    assert cart.items == []
    assert cart.totalItems == 0


def test_remove_item():
    pid = _first_product_id()
    cart_service.add_item(pid, 1)
    cart = cart_service.remove_item(pid)
    assert cart.totalItems == 0


def test_checkout_prices_submitted_items():
    product = get_all_products()[0]
    result = cart_service.checkout([CartItemInput(productId=product.id, quantity=2)])
    assert result.orderId.startswith("ORD-")
    assert result.itemCount == 2
    assert result.totalPrice == round(product.price * 2, 2)


def test_checkout_unknown_product_raises():
    with pytest.raises(KeyError):
        cart_service.checkout([CartItemInput(productId="nope", quantity=1)])
