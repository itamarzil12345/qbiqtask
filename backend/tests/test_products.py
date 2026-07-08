"""Unit tests for the server-side filtering and sorting logic."""
from app.models import Product
from app.services.products import filter_products, query_products, sort_products


def _product(pid: str, name: str, price: float, category: str) -> Product:
    return Product(
        id=pid,
        name=name,
        price=price,
        category=category,
        shortDescription="s",
        longDescription="l",
        thumbnailUrl="t",
        reviews=[],
    )


SAMPLE = [
    _product("1", "Vue Course", 89.0, "Courses"),
    _product("2", "Async Python", 29.99, "E-books"),
    _product("3", "Clean Code", 24.99, "E-books"),
]


def test_filter_by_name_is_case_insensitive():
    result = filter_products(SAMPLE, name="python")
    assert [p.id for p in result] == ["2"]


def test_filter_by_category_exact():
    result = filter_products(SAMPLE, category="E-books")
    assert {p.id for p in result} == {"2", "3"}


def test_filter_no_match_returns_empty():
    assert filter_products(SAMPLE, name="nonexistent") == []


def test_sort_by_price_ascending():
    result = sort_products(SAMPLE, sort_by="price", order="asc")
    assert [p.price for p in result] == [24.99, 29.99, 89.0]


def test_sort_by_name_descending():
    result = sort_products(SAMPLE, sort_by="name", order="desc")
    assert [p.name for p in result] == ["Vue Course", "Clean Code", "Async Python"]


def test_unknown_sort_field_is_noop():
    result = sort_products(SAMPLE, sort_by="rating", order="asc")
    assert [p.id for p in result] == ["1", "2", "3"]


def test_query_combines_filter_and_sort():
    result = query_products(SAMPLE, category="E-books", sort_by="price", order="asc")
    assert [p.id for p in result] == ["3", "2"]
