"""Application configuration and constants."""
import os
from pathlib import Path

# --- Paths ---
BASE_DIR = Path(__file__).resolve().parent
PRODUCTS_FILE = BASE_DIR / "data" / "products.json"

# --- API metadata ---
API_TITLE = "Mini E-Commerce API"
API_VERSION = "1.0.0"
API_PREFIX = "/api"

# --- Redis cache ---
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", "60"))
CACHE_KEY_PREFIX = "shop"

# --- CORS (frontend dev servers) ---
CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS", "http://localhost:5173,http://localhost:8080"
).split(",")

# --- Sorting ---
SORT_NAME = "name"
SORT_PRICE = "price"
SORT_RATING = "rating"
SORT_REVIEWS = "reviews"
ALLOWED_SORT_FIELDS = (SORT_NAME, SORT_PRICE, SORT_RATING, SORT_REVIEWS)
ORDER_ASC = "asc"
ORDER_DESC = "desc"
