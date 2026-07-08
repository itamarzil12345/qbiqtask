"""Shopping cart endpoints backed by the in-memory cart service."""
from fastapi import APIRouter, HTTPException, Path

from ..models import Cart, CartItemInput, CheckoutRequest, CheckoutResult
from ..services import cart as cart_service

router = APIRouter(prefix="/cart", tags=["cart"])


@router.get("", response_model=Cart)
def read_cart() -> Cart:
    return cart_service.get_cart()


@router.post("/items", response_model=Cart, status_code=201)
def add_to_cart(item: CartItemInput) -> Cart:
    try:
        return cart_service.add_item(item.productId, item.quantity)
    except KeyError:
        raise HTTPException(status_code=404, detail="Product not found")


@router.patch("/items/{product_id}", response_model=Cart)
def update_quantity(
    item: CartItemInput, product_id: str = Path(...)
) -> Cart:
    try:
        return cart_service.set_quantity(product_id, item.quantity)
    except KeyError:
        raise HTTPException(status_code=404, detail="Item not in cart")


@router.delete("/items/{product_id}", response_model=Cart)
def remove_from_cart(product_id: str = Path(...)) -> Cart:
    try:
        return cart_service.remove_item(product_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Item not in cart")


@router.delete("", response_model=Cart)
def clear_cart() -> Cart:
    return cart_service.clear_cart()


@router.post("/checkout", response_model=CheckoutResult)
def checkout(payload: CheckoutRequest) -> CheckoutResult:
    """Validate and price a client cart, returning a mock order confirmation."""
    try:
        return cart_service.checkout(payload.items)
    except KeyError:
        raise HTTPException(status_code=404, detail="Product not found")
