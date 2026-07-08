/** App-wide constants: no magic strings scattered through the codebase. */

export const API_BASE_URL = "/api";
export const REQUEST_TIMEOUT_MS = 8000;
export const API_RETRY_COUNT = 2;
export const CART_STORAGE_KEY = "mini-shop-cart";

export const ROUTE_NAMES = {
  products: "products",
  productDetails: "product-details",
  cart: "cart",
  notFound: "not-found",
} as const;

export const SORT_FIELDS = {
  name: "name",
  price: "price",
} as const;

export const SORT_OPTIONS = [
  { label: "Name (A–Z)", sortBy: SORT_FIELDS.name, order: "asc" },
  { label: "Name (Z–A)", sortBy: SORT_FIELDS.name, order: "desc" },
  { label: "Price (low → high)", sortBy: SORT_FIELDS.price, order: "asc" },
  { label: "Price (high → low)", sortBy: SORT_FIELDS.price, order: "desc" },
] as const;

export const SEARCH_DEBOUNCE_MS = 300;
