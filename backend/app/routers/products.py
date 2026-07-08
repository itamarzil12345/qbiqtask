"""Product listing and details endpoints with Redis caching."""
from fastapi import APIRouter, HTTPException, Query

from ..cache import get_cached, invalidate, set_cached
from ..data import (
    delete_product,
    get_all_products,
    get_categories,
    get_product_by_id,
    update_product,
)
from ..models import Product, ProductSummary, ProductUpdate
from ..services.products import query_products

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[ProductSummary])
def list_products(
    name: str | None = Query(None, description="Case-insensitive name filter"),
    category: str | None = Query(None, description="Exact category filter"),
    min_price: float | None = Query(None, ge=0, description="Minimum product price"),
    max_price: float | None = Query(None, ge=0, description="Maximum product price"),
    min_rating: float | None = Query(None, ge=0, le=5, description="Minimum average rating"),
    min_reviews: int | None = Query(None, ge=0, description="Minimum review count"),
    sort_by: str | None = Query(None, description="'name', 'price', 'rating', or 'reviews'"),
    order: str | None = Query("asc", description="'asc' or 'desc'"),
) -> list[Product]:
    """Return products with server-side filtering and sorting (cached)."""
    cache_key = (
        "products:"
        f"{name}:{category}:{min_price}:{max_price}:{min_rating}:{min_reviews}:"
        f"{sort_by}:{order}"
    )
    cached = get_cached(cache_key)
    if cached is not None:
        return [Product(**item) for item in cached]

    results = query_products(
        get_all_products(),
        name=name,
        category=category,
        min_price=min_price,
        max_price=max_price,
        min_rating=min_rating,
        min_reviews=min_reviews,
        sort_by=sort_by,
        order=order,
    )
    set_cached(cache_key, [p.model_dump() for p in results])
    return results


@router.get("/categories", response_model=list[str])
def list_categories() -> list[str]:
    """Return the distinct product categories (for the filter UI)."""
    return get_categories()


@router.get("/{product_id}", response_model=Product)
def get_product(product_id: str) -> Product:
    """Return a single product or 404 when the id is unknown (cached)."""
    cache_key = f"product:{product_id}"
    cached = get_cached(cache_key)
    if cached is not None:
        return Product(**cached)

    product = get_product_by_id(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    set_cached(cache_key, product.model_dump())
    return product


@router.put("/{product_id}", response_model=Product)
def edit_product(product_id: str, payload: ProductUpdate) -> Product:
    """Update editable product fields (admin/edit mode) and drop stale caches."""
    updated = update_product(product_id, payload)
    if updated is None:
        raise HTTPException(status_code=404, detail="Product not found")
    invalidate("product*")  # clears both list and details cache entries
    return updated


@router.delete("/{product_id}", response_model=Product)
def remove_product(product_id: str) -> Product:
    """Delete a product from the catalog (admin/edit mode) and drop stale caches."""
    deleted = delete_product(product_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Product not found")
    invalidate("product*")  # clears both list and details cache entries
    return deleted
