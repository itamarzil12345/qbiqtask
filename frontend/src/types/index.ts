/** Shared domain interfaces used across the frontend. */

export interface ProductReview {
  id: string;
  author: string;
  rating: number;
  comment: string;
}

export interface ProductSummary {
  id: string;
  name: string;
  price: number;
  category: string;
  shortDescription: string;
  thumbnailUrl: string;
}

export interface Product extends ProductSummary {
  longDescription: string;
  reviews: ProductReview[];
}

export interface CartItem {
  productId: string;
  name: string;
  price: number;
  thumbnailUrl: string;
  quantity: number;
}

export interface ProductQuery {
  name?: string;
  category?: string;
  sortBy?: string;
  order?: string;
}

export interface CheckoutResult {
  orderId: string;
  totalPrice: number;
  itemCount: number;
  message: string;
}
