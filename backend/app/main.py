"""FastAPI application entrypoint."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import API_PREFIX, API_TITLE, API_VERSION, CORS_ORIGINS
from .routers import cart, products, settings

# Serve docs under the API prefix so they are reachable through the nginx proxy.
app = FastAPI(
    title=API_TITLE,
    version=API_VERSION,
    docs_url=f"{API_PREFIX}/docs",
    openapi_url=f"{API_PREFIX}/openapi.json",
)

# A wildcard origin ("*") cannot be combined with credentials per the CORS
# spec; the app uses no cookies, so we drop credentials when allowing all.
_allow_all_origins = CORS_ORIGINS == ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=not _allow_all_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router, prefix=API_PREFIX)
app.include_router(cart.router, prefix=API_PREFIX)
app.include_router(settings.router, prefix=API_PREFIX)


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Liveness probe used by Docker and monitoring."""
    return {"status": "ok"}
