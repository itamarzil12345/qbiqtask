"""Server-side product filtering and sorting.

Kept framework-agnostic and pure so it is trivial to unit test.
"""
from ..config import ORDER_DESC, SORT_NAME, SORT_PRICE
from ..models import Product


def filter_products(
    products: list[Product],
    name: str | None = None,
    category: str | None = None,
) -> list[Product]:
    """Filter by case-insensitive name substring and/or exact category."""
    result = products
    if name:
        needle = name.strip().lower()
        result = [p for p in result if needle in p.name.lower()]
    if category:
        wanted = category.strip().lower()
        result = [p for p in result if p.category.lower() == wanted]
    return result


def sort_products(
    products: list[Product],
    sort_by: str | None = None,
    order: str | None = None,
) -> list[Product]:
    """Sort by 'name' or 'price'. Unknown fields leave order untouched."""
    if sort_by not in (SORT_NAME, SORT_PRICE):
        return products
    key = (lambda p: p.name.lower()) if sort_by == SORT_NAME else (lambda p: p.price)
    return sorted(products, key=key, reverse=order == ORDER_DESC)


def query_products(
    products: list[Product],
    name: str | None = None,
    category: str | None = None,
    sort_by: str | None = None,
    order: str | None = None,
) -> list[Product]:
    """Apply filtering then sorting in one call."""
    filtered = filter_products(products, name=name, category=category)
    return sort_products(filtered, sort_by=sort_by, order=order)
