# Mini Shop — Full-Stack Digital Products Store

A small e-commerce platform for digital products (e-books, software licenses,
online courses). Browse products, view details with reviews, and manage a
shopping cart with a mock checkout.

**Stack:** Vue 3 + TypeScript (Composition API, Pinia, Vue Router, Tailwind,
PrimeVue) · Python + FastAPI · Redis (TTL caching) · Docker Compose.

---

## Run it all (one command)

Requires Docker Desktop running.

```bash
docker compose up --build
```

Once everything is healthy the frontend container prints the link to open:

```
  =============================================
   Mini Shop is running
   Frontend  ->  http://localhost:8080
   API docs  ->  http://localhost:8080/api/docs
  =============================================
```

Then open **http://localhost:8080**.

| Service  | URL                                | Notes                          |
| -------- | ---------------------------------- | ------------------------------ |
| Frontend | http://localhost:8080              | Vue app (served by nginx)      |
| API      | http://localhost:8080/api          | Proxied through nginx          |
| Docs     | http://localhost:8080/api/docs     | Swagger UI (FastAPI)           |

The interactive OpenAPI docs (Swagger UI) are served at `/api/docs`. When
running the backend directly (below) they are at http://localhost:8000/api/docs.

Stop with `Ctrl+C`, then `docker compose down`.

---

## Architecture

```
qbiqtask/
├── docker-compose.yml        # redis + backend + frontend
├── backend/                  # FastAPI REST API
│   └── app/
│       ├── main.py           # app factory, CORS, routers
│       ├── config.py         # constants (TTL, Redis URL, sort fields…)
│       ├── models.py         # Pydantic models (Product, CartItem, …)
│       ├── data.py           # mock JSON "database" repository
│       ├── cache.py          # Redis cache with TTL + graceful fallback
│       ├── services/         # pure business logic (filter/sort, cart)
│       ├── routers/          # HTTP layer (products, cart)
│       └── data/products.json
└── frontend/                 # Vue 3 + TS SPA
    └── src/
        ├── api/              # typed fetch client (timeout + retry)
        ├── stores/cart.ts    # Pinia global cart (localStorage-persisted)
        ├── composables/      # useAsyncData (loading/error/data)
        ├── components/       # ProductCard, FilterBar, skeletons, …
        └── views/            # List, Details, Cart, 404
```

The design keeps a clean separation: **routers** (HTTP) → **services** (pure,
testable logic) → **data** (repository). Filtering and sorting happen entirely
server-side.

---

## Backend API

Base path: `/api`. Full interactive docs at `/api/docs`.

| Method   | Endpoint                     | Description                                            |
| -------- | ---------------------------- | ------------------------------------------------------ |
| `GET`    | `/api/products`              | List products. Query params below. **Cached (TTL 60s)**. |
| `GET`    | `/api/products/categories`   | Distinct categories (for the filter UI).               |
| `GET`    | `/api/products/{id}`         | Single product with `longDescription` + `reviews`. `404` if unknown. |
| `GET`    | `/api/cart`                  | Read the server-side (in-memory) cart.                 |
| `POST`   | `/api/cart/items`            | Add an item `{ productId, quantity }`.                 |
| `PATCH`  | `/api/cart/items/{id}`       | Set an item's quantity (`0` removes it).               |
| `DELETE` | `/api/cart/items/{id}`       | Remove an item.                                        |
| `DELETE` | `/api/cart`                  | Clear the cart.                                         |
| `POST`   | `/api/cart/checkout`         | Validate + price a submitted cart → mock order.        |
| `GET`    | `/health`                    | Liveness probe.                                        |

**Product list query params** (all optional, combinable):

| Param      | Example        | Effect                                    |
| ---------- | -------------- | ----------------------------------------- |
| `name`     | `?name=python` | Case-insensitive substring match on name. |
| `category` | `?category=E-books` | Exact category filter.               |
| `sort_by`  | `?sort_by=price` | Sort by `price` or `name`.              |
| `order`    | `?order=desc`  | `asc` (default) or `desc`.                |

Example:

```bash
curl "http://localhost:8080/api/products?category=Courses&sort_by=price&order=asc"
```

### Caching (Redis, TTL)

Product-list responses are cached in Redis keyed by their query parameters with
a 60-second TTL (`CACHE_TTL_SECONDS`). If Redis is unavailable the cache layer
degrades gracefully and the API keeps serving from the mock database.

### Cart model note

The **frontend Pinia store is the source of truth** for the cart (persisted to
`localStorage` for instant UX). The backend exposes an equivalent set of cart
endpoints, and `/cart/checkout` re-validates and re-prices the submitted cart
against the server catalog before confirming the mock order.

---

## Local development (without Docker)

### Backend

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload        # http://localhost:8000
pytest                               # run backend tests
```

Redis is optional locally — caching auto-disables if it can't connect. To enable
it: `docker run -p 6379:6379 redis:7-alpine`.

### Frontend

```bash
cd frontend
npm install
npm run dev                          # http://localhost:5173 (proxies /api → :8000)
npm run test                         # run Vitest unit tests
npm run build                        # type-check + production build
```

---

## Testing

- **Backend** (`pytest`): 13 tests covering server-side filtering/sorting logic
  and the cart service (add, update, remove, checkout pricing).
- **Frontend** (`vitest`): Pinia cart-store tests (add, merge quantities,
  remove, totals, clear).

---

## Notable details

- **TypeScript everywhere**, with shared interfaces (`Product`, `ProductReview`,
  `CartItem`, …) in `frontend/src/types`.
- **Loading states**: skeleton loaders on list + details, spinner on checkout.
- **Error handling**: 404 page for unknown routes, "product not found" state,
  API-failure retry UI, request timeout + retry for flaky networks.
- **Accessibility**: keyboard-navigable controls, `aria-label`s, `role="alert"`
  / `aria-live` regions, visible focus rings.
- **Responsive**: mobile-first layouts (grid collapses to a single column).
