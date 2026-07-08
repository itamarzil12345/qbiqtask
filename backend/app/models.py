"""Pydantic domain models shared across the API."""
from pydantic import BaseModel, Field, model_validator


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
    averageRating: float = 0.0
    reviewCount: int = 0


class Product(ProductSummary):
    """Full product shape used by the details endpoint."""

    longDescription: str
    reviews: list[ProductReview] = Field(default_factory=list)

    @model_validator(mode="after")
    def add_review_summary(self) -> "Product":
        """Keep list-card metadata derived from the canonical reviews."""
        self.reviewCount = len(self.reviews)
        if self.reviewCount == 0:
            self.averageRating = 0.0
            return self
        total_rating = sum(review.rating for review in self.reviews)
        self.averageRating = round(total_rating / self.reviewCount, 1)
        return self


class ProductUpdate(BaseModel):
    """Editable product fields (id and reviews are immutable here)."""

    name: str = Field(min_length=1)
    price: float = Field(ge=0)
    category: str = Field(min_length=1)
    shortDescription: str
    longDescription: str
    thumbnailUrl: str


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


class FilterSettings(BaseModel):
    """Which filter controls are shown to end users in view mode."""

    searchByName: bool = True
    filterByCategory: bool = True
    priceRange: bool = True
    ratingFilter: bool = True
    reviewsFilter: bool = True
    sortOptions: bool = True
