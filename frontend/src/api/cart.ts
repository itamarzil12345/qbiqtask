/** Cart API calls (used for the mock server-side checkout). */
import type { CartItem, CheckoutResult } from "@/types";
import { request } from "./client";

interface CheckoutPayload {
  items: Array<{ productId: string; quantity: number }>;
}

export function checkout(items: CartItem[]): Promise<CheckoutResult> {
  const payload: CheckoutPayload = {
    items: items.map((i) => ({ productId: i.productId, quantity: i.quantity })),
  };
  // Push the current cart to the server, then finalise the mock order.
  return request<CheckoutResult>("/cart/checkout", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
