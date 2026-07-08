/** Product API calls. */
import type { Product, ProductQuery, ProductSummary } from "@/types";
import { request } from "./client";

function toQueryString(query: ProductQuery): string {
  const params = new URLSearchParams();
  if (query.name) params.set("name", query.name);
  if (query.category) params.set("category", query.category);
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
