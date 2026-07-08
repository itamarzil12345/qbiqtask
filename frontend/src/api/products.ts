/** Product API calls. */
import type { Product, ProductQuery, ProductSummary, ProductUpdate } from "@/types";
import { request } from "./client";

function toQueryString(query: ProductQuery): string {
  const params = new URLSearchParams();
  if (query.name) params.set("name", query.name);
  if (query.category) params.set("category", query.category);
  if (query.minPrice !== undefined) params.set("min_price", String(query.minPrice));
  if (query.maxPrice !== undefined) params.set("max_price", String(query.maxPrice));
  if (query.minRating !== undefined) params.set("min_rating", String(query.minRating));
  if (query.minReviews !== undefined) params.set("min_reviews", String(query.minReviews));
  if (query.sortBy) params.set("sort_by", query.sortBy);
  if (query.order) params.set("order", query.order);
  const qs = params.toString();
  return qs ? `?${qs}` : "";
}

export function fetchProducts(query: ProductQuery = {}): Promise<ProductSummary[]> {
  return request<ProductSummary[]>(`/products${toQueryString(query)}`);
}

export function fetchProduct(id: string): Promise<Product> {
  return request<Product>(`/products/${encodeURIComponent(id)}`);
}

export function fetchCategories(): Promise<string[]> {
  return request<string[]>("/products/categories");
}

export function updateProduct(id: string, payload: ProductUpdate): Promise<Product> {
  return request<Product>(`/products/${encodeURIComponent(id)}`, {
    method: "PUT",
    body: JSON.stringify(payload),
  });
}

export function deleteProduct(id: string): Promise<Product> {
  return request<Product>(`/products/${encodeURIComponent(id)}`, {
    method: "DELETE",
  });
}
