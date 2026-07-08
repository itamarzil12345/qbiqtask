import { beforeEach, describe, expect, it } from "vitest";
import { createPinia, setActivePinia } from "pinia";
import { useCartStore } from "@/stores/cart";
import type { Product } from "@/types";

const PRODUCT: Product = {
  id: "p1",
  name: "Test Product",
  price: 10,
  category: "E-books",
  shortDescription: "s",
  longDescription: "l",
  thumbnailUrl: "t",
  reviews: [],
};

describe("cart store", () => {
  beforeEach(() => {
    localStorage.clear();
    setActivePinia(createPinia());
  });

  it("adds a product and computes totals", () => {
    const cart = useCartStore();
    cart.addToCart(PRODUCT, 2);
    expect(cart.totalItems).toBe(2);
    expect(cart.totalPrice).toBe(20);
  });

  it("increments quantity when adding an existing product", () => {
    const cart = useCartStore();
    cart.addToCart(PRODUCT);
    cart.addToCart(PRODUCT);
    expect(cart.items).toHaveLength(1);
    expect(cart.items[0].quantity).toBe(2);
  });

  it("removes an item when quantity drops to zero", () => {
    const cart = useCartStore();
    cart.addToCart(PRODUCT, 1);
    cart.setQuantity(PRODUCT.id, 0);
    expect(cart.items).toHaveLength(0);
    expect(cart.totalItems).toBe(0);
  });

  it("removes an item explicitly", () => {
    const cart = useCartStore();
    cart.addToCart(PRODUCT);
    cart.removeFromCart(PRODUCT.id);
    expect(cart.items).toHaveLength(0);
  });

  it("clears the cart", () => {
    const cart = useCartStore();
    cart.addToCart(PRODUCT, 3);
    cart.clear();
    expect(cart.totalItems).toBe(0);
  });
});
