/** App-wide constants: no magic strings scattered through the codebase. */

// In production (e.g. Render static hosting) the API lives on a separate origin,
// injected at build time as VITE_API_ORIGIN (host only, no scheme). Locally and
// under docker-compose it is unset, so we use the same-origin "/api" proxy.
const apiOrigin = import.meta.env.VITE_API_ORIGIN;
export const API_BASE_URL = apiOrigin ? `https://${apiOrigin}/api` : "/api";
export const REQUEST_TIMEOUT_MS = 8000;
export const API_RETRY_COUNT = 2;
export const CART_STORAGE_KEY = "mini-shop-cart";
export const EDIT_MODE_STORAGE_KEY = "mini-shop-edit-mode";

export const ROUTE_NAMES = {
  products: "products",
  productDetails: "product-details",
  cart: "cart",
  notFound: "not-found",
} as const;

export const SORT_FIELDS = {
  name: "name",
  price: "price",
  rating: "rating",
  reviews: "reviews",
} as const;

export const SORT_OPTIONS = [
  { label: "Featured: highest rated", sortBy: SORT_FIELDS.rating, order: "desc" },
  { label: "Name (A–Z)", sortBy: SORT_FIELDS.name, order: "asc" },
  { label: "Name (Z–A)", sortBy: SORT_FIELDS.name, order: "desc" },
  { label: "Price (low → high)", sortBy: SORT_FIELDS.price, order: "asc" },
  { label: "Price (high → low)", sortBy: SORT_FIELDS.price, order: "desc" },
  { label: "Most reviewed", sortBy: SORT_FIELDS.reviews, order: "desc" },
] as const;

export const SEARCH_DEBOUNCE_MS = 300;
