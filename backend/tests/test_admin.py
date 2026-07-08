"""Unit tests for admin edit-mode features: product update + filter settings."""
import pytest

from app.data import get_all_products, update_product
from app.models import FilterSettings, ProductUpdate
from app.services import settings as settings_service


def _update_for(product) -> ProductUpdate:
    return ProductUpdate(
        name=product.name,
        price=product.price,
        category=product.category,
        shortDescription=product.shortDescription,
        longDescription=product.longDescription,
        thumbnailUrl=product.thumbnailUrl,
    )


def test_update_changes_editable_fields_and_preserves_reviews():
    original = get_all_products()[0]
    payload = _update_for(original)
    payload.name = "Renamed Product"
    payload.price = 123.45
    try:
        updated = update_product(original.id, payload)
        assert updated is not None
        assert updated.name == "Renamed Product"
        assert updated.price == 123.45
        assert updated.id == original.id
        # Reviews are immutable via this endpoint and derived fields stay valid.
        assert updated.reviews == original.reviews
        assert updated.reviewCount == len(original.reviews)
    finally:
        update_product(original.id, _update_for(original))  # restore


def test_update_unknown_product_returns_none():
    payload = ProductUpdate(
        name="x", price=1, category="c",
        shortDescription="s", longDescription="l", thumbnailUrl="t",
    )
    assert update_product("does-not-exist", payload) is None


@pytest.fixture(autouse=True)
def _restore_settings():
    yield
    settings_service.set_filters(FilterSettings())


def test_filter_settings_roundtrip():
    settings_service.set_filters(
        FilterSettings(searchByName=False, filterByCategory=True, sortOptions=False)
    )
    got = settings_service.get_filters()
    assert got.searchByName is False
    assert got.filterByCategory is True
    assert got.sortOptions is False
