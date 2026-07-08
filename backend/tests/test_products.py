"""Unit tests for the server-side filtering and sorting logic."""
from app.models import Product, ProductReview
from app.services.products import filter_products, query_products, sort_products


def _product(
    pid: str,
    name: str,
    price: float,
    category: str,
    ratings: list[int] | None = None,
) -> Product:
    return Product(
        id=pid,
        name=name,
        price=price,
        category=category,
        shortDescription="s",
        longDescription="l",
        thumbnailUrl="t",
        reviews=[
            ProductReview(id=f"{pid}-{index}", author="A", rating=rating, comment="c")
            for index, rating in enumerate(ratings or [], start=1)
        ],
    )


SAMPLE = [
    _product("1", "Vue Course", 89.0, "Courses", [5, 5]),
    _product("2", "Async Python", 29.99, "E-books", [4]),
    _product("3", "Clean Code", 24.99, "E-books", [3, 4]),
]


def test_filter_by_name_is_case_insensitive():
    result = filter_products(SAMPLE, name="python")
    assert [p.id for p in result] == ["2"]


def test_filter_by_category_exact():
    result = filter_products(SAMPLE, category="E-books")
    assert {p.id for p in result} == {"2", "3"}


def test_filter_by_price_range():
    result = filter_products(SAMPLE, min_price=25, max_price=80)
    assert [p.id for p in result] == ["2"]


def test_filter_by_min_rating_and_reviews():
    result = filter_products(SAMPLE, min_rating=4.5, min_reviews=2)
    assert [p.id for p in result] == ["1"]


def test_filter_no_match_returns_empty():
    assert filter_products(SAMPLE, name="nonexistent") == []


def test_sort_by_price_ascending():
    result = sort_products(SAMPLE, sort_by="price", order="asc")
    assert [p.price for p in result] == [24.99, 29.99, 89.0]


def test_sort_by_name_descending():
    result = sort_products(SAMPLE, sort_by="name", order="desc")
    assert [p.name for p in result] == ["Vue Course", "Clean Code", "Async Python"]


def test_sort_by_rating_descending():
    result = sort_products(SAMPLE, sort_by="rating", order="desc")
    assert [p.id for p in result] == ["1", "2", "3"]


def test_sort_by_review_count_descending():
    result = sort_products(SAMPLE, sort_by="reviews", order="desc")
    assert [p.id for p in result] == ["1", "3", "2"]


def test_unknown_sort_field_is_noop():
    result = sort_products(SAMPLE, sort_by="newest", order="asc")
    assert [p.id for p in result] == ["1", "2", "3"]


def test_query_combines_filter_and_sort():
    result = query_products(SAMPLE, category="E-books", sort_by="price", order="asc")
    assert [p.id for p in result] == ["3", "2"]
