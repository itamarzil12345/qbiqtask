"""Mock database: products seeded from JSON, with edits persisted to Redis.

The base catalog is loaded from ``products.json``. Admin edits made through the
API are overlaid on that seed and written through to the durable store
(:mod:`app.store`) so they survive a restart or redeploy. When Redis is
unavailable, edits live only in memory for the process lifetime.
"""
import json

from . import store
from .config import PRODUCTS_FILE
from .models import Product, ProductUpdate

# Durable-store key holding a {product_id: product_dict} map of admin edits.
_OVERRIDES_KEY = "product_overrides"

_products: dict[str, Product] | None = None


def _store() -> dict[str, Product]:
    """Lazily build the id -> Product map: JSON seed overlaid with saved edits."""
    global _products
    if _products is None:
        with PRODUCTS_FILE.open(encoding="utf-8") as fh:
            raw = json.load(fh)
        products = {item["id"]: Product(**item) for item in raw}
        for pid, data in (store.load(_OVERRIDES_KEY) or {}).items():
            if pid in products:  # ignore edits for products no longer in the seed
                products[pid] = Product(**data)
        _products = products
    return _products


def get_all_products() -> list[Product]:
    """Return every product in insertion order."""
    return list(_store().values())


def get_product_by_id(product_id: str) -> Product | None:
    """Return a single product, or None when the id is unknown."""
    return _store().get(product_id)


def update_product(product_id: str, data: ProductUpdate) -> Product | None:
    """Apply editable fields, persist the edit, and return it (None if unknown)."""
    products = _store()
    product = products.get(product_id)
    if product is None:
        return None
    updated = product.model_copy(update=data.model_dump())
    products[product_id] = updated
    overrides = store.load(_OVERRIDES_KEY) or {}
    overrides[product_id] = updated.model_dump()
    store.save(_OVERRIDES_KEY, overrides)
    return updated


def get_categories() -> list[str]:
    """Return the distinct, sorted list of product categories."""
    return sorted({p.category for p in _store().values()})
