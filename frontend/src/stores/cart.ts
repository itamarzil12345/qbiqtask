/** Global shopping cart state (Pinia), persisted to localStorage. */
import { defineStore } from "pinia";
import { computed, ref, watch } from "vue";
import type { CartItem, Product, ProductSummary } from "@/types";
import { CART_STORAGE_KEY } from "@/constants";

function loadPersisted(): CartItem[] {
  try {
    const raw = localStorage.getItem(CART_STORAGE_KEY);
    return raw ? (JSON.parse(raw) as CartItem[]) : [];
  } catch {
    return [];
  }
}

export const useCartStore = defineStore("cart", () => {
  const items = ref<CartItem[]>(loadPersisted());

  const totalItems = computed(() =>
    items.value.reduce((sum, item) => sum + item.quantity, 0),
  );
  const totalPrice = computed(() =>
    Number(
      items.value.reduce((sum, item) => sum + item.price * item.quantity, 0).toFixed(2),
    ),
  );

  function find(productId: string): CartItem | undefined {
    return items.value.find((item) => item.productId === productId);
  }

  function addToCart(product: Product | ProductSummary, quantity = 1): void {
    const existing = find(product.id);
    if (existing) {
      existing.quantity += quantity;
      return;
    }
    items.value.push({
      productId: product.id,
      name: product.name,
      price: product.price,
      thumbnailUrl: product.thumbnailUrl,
      quantity,
    });
  }

  function setQuantity(productId: string, quantity: number): void {
    const item = find(productId);
    if (!item) return;
    if (quantity <= 0) {
      removeFromCart(productId);
      return;
    }
    item.quantity = quantity;
  }

  function removeFromCart(productId: string): void {
    items.value = items.value.filter((item) => item.productId !== productId);
  }

  function clear(): void {
    items.value = [];
  }

  watch(
    items,
    (value) => localStorage.setItem(CART_STORAGE_KEY, JSON.stringify(value)),
    { deep: true },
  );

  return {
    items,
    totalItems,
    totalPrice,
    addToCart,
    setQuantity,
    removeFromCart,
    clear,
  };
});
