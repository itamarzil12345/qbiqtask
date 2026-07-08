"""In-memory shopping cart service (single mock cart, no auth).

Suitable for the assignment's mock-database requirement. State resets on
restart. The frontend Pinia store is the primary source of truth; these
endpoints expose equivalent server-side cart operations.
"""
import uuid

from ..data import get_product_by_id
from ..models import Cart, CartItem, CartItemInput, CheckoutResult

# productId -> quantity
_store: dict[str, int] = {}


def _build_cart() -> Cart:
    items: list[CartItem] = []
    for product_id, quantity in _store.items():
        product = get_product_by_id(product_id)
        if product is None:
            continue
        items.append(
            CartItem(
                productId=product.id,
                name=product.name,
                price=product.price,
                thumbnailUrl=product.thumbnailUrl,
                quantity=quantity,
            )
        )
    total_price = round(sum(i.price * i.quantity for i in items), 2)
    total_items = sum(i.quantity for i in items)
    return Cart(items=items, totalItems=total_items, totalPrice=total_price)


def get_cart() -> Cart:
    return _build_cart()


def add_item(product_id: str, quantity: int) -> Cart:
    """Add quantity to the cart. Raises KeyError for unknown products."""
    if get_product_by_id(product_id) is None:
        raise KeyError(product_id)
    _store[product_id] = _store.get(product_id, 0) + quantity
    return _build_cart()


def set_quantity(product_id: str, quantity: int) -> Cart:
    """Set an absolute quantity; a value <= 0 removes the item."""
    if product_id not in _store:
        raise KeyError(product_id)
    if quantity <= 0:
        _store.pop(product_id, None)
    else:
        _store[product_id] = quantity
    return _build_cart()


def remove_item(product_id: str) -> Cart:
    if product_id not in _store:
        raise KeyError(product_id)
    _store.pop(product_id, None)
    return _build_cart()


def clear_cart() -> Cart:
    _store.clear()
    return _build_cart()


def checkout(items: list[CartItemInput]) -> CheckoutResult:
    """Validate and price a client-submitted cart, returning a mock order.

    The frontend Pinia store is authoritative, so the cart is priced from the
    server-side catalog at checkout time rather than trusting client prices.
    Unknown product ids raise KeyError.
    """
    total_price = 0.0
    item_count = 0
    for entry in items:
        product = get_product_by_id(entry.productId)
        if product is None:
            raise KeyError(entry.productId)
        total_price += product.price * entry.quantity
        item_count += entry.quantity
    order_id = f"ORD-{uuid.uuid4().hex[:8].upper()}"
    return CheckoutResult(
        orderId=order_id,
        totalPrice=round(total_price, 2),
        itemCount=item_count,
        message="Order placed successfully.",
    )
