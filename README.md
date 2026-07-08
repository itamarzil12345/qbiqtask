# Mini Shop — Full-Stack Digital Products Store

A small e-commerce platform for digital products (e-books, software licenses,
online courses). Browse products, view details with reviews, and manage a
shopping cart with a mock checkout.

**Stack:** Vue 3 + TypeScript (Composition API, Pinia, Vue Router, Tailwind,
PrimeVue) · Python + FastAPI · Redis (TTL cache + durable store) · Docker Compose
· one-command deploy to Render via a committed Blueprint.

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

## Deploy to Render

The repo ships a [`render.yaml`](render.yaml) **Blueprint** that provisions the
whole stack in one shot — no `.env` file or manual config needed.

1. Push this repo to GitHub.
2. In Render: **New → Blueprint**, connect the repo, and **Apply**. Render reads
   `render.yaml` and creates three services:

   | Service             | Type                | Notes                                             |
   | ------------------- | ------------------- | ------------------------------------------------- |
   | `qbiq-minishop-web` | Static site (CDN)   | Vue SPA. Public URL. Never cold-starts.           |
   | `qbiq-minishop-api` | Docker web service  | FastAPI. Free tier sleeps when idle.              |
   | `qbiq-minishop-kv`  | Key Value (Redis)   | TTL cache **and** durable store for edits.        |

3. Open the `qbiq-minishop-web` URL. Done.

**How it wires together (all automatic):**

- The frontend calls the backend directly; its host is injected at build time via
  `VITE_API_ORIGIN` (set in `render.yaml`). Locally that var is unset, so the app
  falls back to the same-origin `/api` nginx proxy — `docker compose` is unchanged.
- `REDIS_URL` is injected into the API from the Key Value service.
- CORS is `*` on the API (the app uses no cookies), so cross-origin calls just work.

**Notes:**

- Free web services **spin down when idle** — the first request after a nap takes
  ~30–50s while the container wakes (the static frontend never sleeps). Upgrade the
  API to a paid instance to remove the cold start.
- Free Key Value survives app restarts/redeploys but isn't guaranteed durable
  across a Redis-side restart — fine for a demo.
- If Render appends a suffix to the API service name (global name collision),
  update `VITE_API_ORIGIN` in `render.yaml` to match and redeploy the frontend.

---

## Architecture

```
qbiqtask/
├── docker-compose.yml        # redis + backend + frontend
├── render.yaml               # Render Blueprint (web + api + key-value)
├── backend/                  # FastAPI REST API
│   └── app/
│       ├── main.py           # app factory, CORS, routers
│       ├── config.py         # constants (TTL, Redis URL, sort fields…)
│       ├── models.py         # Pydantic models (Product, CartItem, …)
│       ├── data.py           # product repo: JSON seed + persisted edits
│       ├── redis_client.py   # shared Redis connection (graceful fallback)
│       ├── cache.py          # Redis TTL cache (shop:*)
│       ├── store.py          # durable Redis store for edits/settings (shop:store:*)
│       ├── services/         # pure business logic (filter/sort, cart, settings)
│       ├── routers/          # HTTP layer (products, cart, settings)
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
| `PUT`    | `/api/products/{id}`         | **Edit mode**: update product fields; invalidates caches. `404` if unknown. |
| `DELETE` | `/api/products/{id}`         | **Edit mode**: remove a product from the shop; invalidates caches. `404` if unknown. |
| `GET`    | `/api/cart`                  | Read the server-side (in-memory) cart.                 |
| `POST`   | `/api/cart/items`            | Add an item `{ productId, quantity }`.                 |
| `PATCH`  | `/api/cart/items/{id}`       | Set an item's quantity (`0` removes it).               |
| `DELETE` | `/api/cart/items/{id}`       | Remove an item.                                        |
| `DELETE` | `/api/cart`                  | Clear the cart.                                         |
| `POST`   | `/api/cart/checkout`         | Validate + price a submitted cart → mock order.        |
| `GET`    | `/api/settings/filters`      | **Edit mode**: which filters are shown to end users.   |
| `PUT`    | `/api/settings/filters`      | **Edit mode**: update which filters end users see.     |
| `GET`    | `/health`                    | Liveness probe.                                        |

**Product list query params** (all optional, combinable):

| Param      | Example        | Effect                                    |
| ---------- | -------------- | ----------------------------------------- |
| `name`     | `?name=python` | Case-insensitive substring match on name. |
| `category` | `?category=E-books` | Exact category filter.               |
| `min_price` | `?min_price=25` | Minimum product price.                  |
| `max_price` | `?max_price=80` | Maximum product price.                  |
| `min_rating` | `?min_rating=4.5` | Minimum average review rating.       |
| `min_reviews` | `?min_reviews=2` | Minimum number of reviews.           |
| `sort_by`  | `?sort_by=price` | Sort by `price`, `name`, `rating`, or `reviews`. |
| `order`    | `?order=desc`  | `asc` (default) or `desc`.                |

Example:

```bash
curl "http://localhost:8080/api/products?category=Courses&sort_by=price&order=asc"
```

### Caching (Redis, TTL)

Product-list responses are cached in Redis keyed by their query parameters with
a 60-second TTL (`CACHE_TTL_SECONDS`). If Redis is unavailable the cache layer
degrades gracefully and the API keeps serving from the mock database.

### Persistence (Redis, durable store)

The same Redis doubles as a small **durable store** under a separate
`shop:store:` namespace (distinct from the TTL cache, so a cache flush never
touches it). Admin **product edits** and the **filter-visibility settings** are
written through to it, so they survive an API restart or redeploy. The catalog is
seeded from `data/products.json` and edits are overlaid on that seed. If Redis is
down, the app still runs — edits just live in memory for the process lifetime.

### Cart model note

The **frontend Pinia store is the source of truth** for the cart (persisted to
`localStorage` for instant UX). The backend exposes an equivalent set of cart
endpoints, and `/cart/checkout` re-validates and re-prices the submitted cart
against the server catalog before confirming the mock order.

---

## Edit mode (admin)

A **View / Edit** toggle in the header (persisted to `localStorage`) switches the
shop between the end-user experience and an admin edit mode:

- **Edit product details** — on a product page, edit mode replaces the info panel
  with a form (name, price, category, descriptions, thumbnail). Saving `PUT`s to
  the backend, and deleting calls `DELETE /api/products/{id}`. Both update the
  catalog and **invalidate the Redis caches** so the change is visible immediately.
- **Configure visible filters** — on the list page, edit mode shows a panel to
  choose which filters end users see (search, category, price, rating, reviews,
  sort). The choice is saved via `PUT /api/settings/filters` and the FilterBar
  renders only the enabled controls in view mode.

Both are **persisted to Redis** (see [Persistence](#persistence-redis-durable-store)),
so edits survive a restart or redeploy; without Redis they fall back to in-memory
for the process lifetime. This app treats every visitor as an admin (no auth) —
it's a demo, not a production store.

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

- **Backend** (`pytest`): 24 tests covering server-side filtering/sorting logic,
  the cart service (add, update, remove, checkout pricing), and the admin
  edit/settings routes (HTTP-level + service-level).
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
