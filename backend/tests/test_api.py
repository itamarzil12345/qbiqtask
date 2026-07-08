"""HTTP-level tests that verify routes are wired up (not just services)."""
from fastapi.testclient import TestClient

from app import data as product_data
from app.main import app

client = TestClient(app)

DEFAULT_FILTERS = {
    "searchByName": True,
    "filterByCategory": True,
    "priceRange": True,
    "ratingFilter": True,
    "reviewsFilter": True,
    "sortOptions": True,
}


def test_filter_settings_routes_are_registered():
    response = client.get("/api/settings/filters")
    assert response.status_code == 200
    assert "priceRange" in response.json()


def test_update_filter_settings_via_api():
    payload = {**DEFAULT_FILTERS, "priceRange": False}
    try:
        response = client.put("/api/settings/filters", json=payload)
        assert response.status_code == 200
        assert response.json()["priceRange"] is False
    finally:
        client.put("/api/settings/filters", json=DEFAULT_FILTERS)


def test_edit_product_via_api_and_restore():
    product = client.get("/api/products").json()[0]
    original = client.get(f"/api/products/{product['id']}").json()
    edit = {**{k: original[k] for k in
                ("name", "price", "category", "shortDescription",
                 "longDescription", "thumbnailUrl")}, "name": "API Edited"}
    try:
        response = client.put(f"/api/products/{product['id']}", json=edit)
        assert response.status_code == 200
        assert response.json()["name"] == "API Edited"
    finally:
        client.put(f"/api/products/{product['id']}", json={**edit, "name": original["name"]})


def test_edit_unknown_product_returns_404():
    payload = {
        "name": "x", "price": 1, "category": "c",
        "shortDescription": "s", "longDescription": "l", "thumbnailUrl": "t",
    }
    assert client.put("/api/products/nope", json=payload).status_code == 404


def test_delete_product_via_api():
    product = client.get("/api/products").json()[0]
    try:
        response = client.delete(f"/api/products/{product['id']}")
        assert response.status_code == 200
        assert response.json()["id"] == product["id"]
        assert client.get(f"/api/products/{product['id']}").status_code == 404
        product_ids = {item["id"] for item in client.get("/api/products").json()}
        assert product["id"] not in product_ids
    finally:
        product_data._products = None


def test_delete_unknown_product_returns_404():
    assert client.delete("/api/products/nope").status_code == 404
