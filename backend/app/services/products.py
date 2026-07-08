"""Server-side product filtering and sorting.

Kept framework-agnostic and pure so it is trivial to unit test.
"""
from ..config import ORDER_DESC, SORT_NAME, SORT_PRICE, SORT_RATING, SORT_REVIEWS
from ..models import Product


def filter_products(
    products: list[Product],
    name: str | None = None,
    category: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    min_rating: float | None = None,
    min_reviews: int | None = None,
) -> list[Product]:
    """Filter products by search, category, price, rating, and review volume."""
    result = products
    if name:
        needle = name.strip().lower()
        result = [p for p in result if needle in p.name.lower()]
    if category:
        wanted = category.strip().lower()
        result = [p for p in result if p.category.lower() == wanted]
    if min_price is not None:
        result = [p for p in result if p.price >= min_price]
    if max_price is not None:
        result = [p for p in result if p.price <= max_price]
    if min_rating is not None:
        result = [p for p in result if p.averageRating >= min_rating]
    if min_reviews is not None:
        result = [p for p in result if p.reviewCount >= min_reviews]
    return result


def sort_products(
    products: list[Product],
    sort_by: str | None = None,
    order: str | None = None,
) -> list[Product]:
    """Sort by supported product fields. Unknown fields leave order untouched."""
    if sort_by not in (SORT_NAME, SORT_PRICE, SORT_RATING, SORT_REVIEWS):
        return products
    sorters = {
        SORT_NAME: lambda p: p.name.lower(),
        SORT_PRICE: lambda p: p.price,
        SORT_RATING: lambda p: p.averageRating,
        SORT_REVIEWS: lambda p: p.reviewCount,
    }
    key = sorters[sort_by]
    return sorted(products, key=key, reverse=order == ORDER_DESC)


def query_products(
    products: list[Product],
    name: str | None = None,
    category: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    min_rating: float | None = None,
    min_reviews: int | None = None,
    sort_by: str | None = None,
    order: str | None = None,
) -> list[Product]:
    """Apply filtering then sorting in one call."""
    filtered = filter_products(
        products,
        name=name,
        category=category,
        min_price=min_price,
        max_price=max_price,
        min_rating=min_rating,
        min_reviews=min_reviews,
    )
    return sort_products(filtered, sort_by=sort_by, order=order)
