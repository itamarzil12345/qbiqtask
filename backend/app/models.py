"""Pydantic domain models shared across the API."""
from pydantic import BaseModel, Field


class ProductReview(BaseModel):
    id: str
    author: str
    rating: int = Field(ge=1, le=5)
    comment: str


class ProductSummary(BaseModel):
    """Lightweight product shape used by the list endpoint."""

    id: str
    name: str
    price: float
    category: str
    shortDescription: str
    thumbnailUrl: str


class Product(ProductSummary):
    """Full product shape used by the details endpoint."""

    longDescription: str
    reviews: list[ProductReview] = []


class CartItemInput(BaseModel):
    productId: str
    quantity: int = Field(default=1, ge=1)


class CartItem(BaseModel):
    productId: str
    name: str
    price: float
    thumbnailUrl: str
    quantity: int = Field(ge=1)


class Cart(BaseModel):
    items: list[CartItem] = []
    totalItems: int = 0
    totalPrice: float = 0.0


class CheckoutRequest(BaseModel):
    items: list[CartItemInput] = []


class CheckoutResult(BaseModel):
    orderId: str
    totalPrice: float
    itemCount: int
    message: str
