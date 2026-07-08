"""Mock database: loads products from JSON into an in-memory repository."""
import json
from functools import lru_cache

from .config import PRODUCTS_FILE
from .models import Product


@lru_cache(maxsize=1)
def _load_products() -> list[Product]:
    with PRODUCTS_FILE.open(encoding="utf-8") as fh:
        raw = json.load(fh)
    return [Product(**item) for item in raw]


def get_all_products() -> list[Product]:
    """Return a copy of every product in the mock database."""
    return list(_load_products())


def get_product_by_id(product_id: str) -> Product | None:
    """Return a single product, or None when the id is unknown."""
    return next((p for p in _load_products() if p.id == product_id), None)


def get_categories() -> list[str]:
    """Return the distinct, sorted list of product categories."""
    return sorted({p.category for p in _load_products()})
