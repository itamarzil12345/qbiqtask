<script setup lang="ts">
import { ref } from "vue";
import { RouterLink } from "vue-router";
import { storeToRefs } from "pinia";
import QuantityStepper from "@/components/QuantityStepper.vue";
import { useCartStore } from "@/stores/cart";
import { checkout } from "@/api/cart";
import { ApiError } from "@/api/client";
import { ROUTE_NAMES } from "@/constants";
import { formatPrice } from "@/utils/format";

const cart = useCartStore();
const { items, totalItems, totalPrice } = storeToRefs(cart);

const submitting = ref(false);
const orderId = ref<string | null>(null);
const error = ref<string | null>(null);

async function placeOrder(): Promise<void> {
  submitting.value = true;
  error.value = null;
  try {
    const result = await checkout(items.value);
    orderId.value = result.orderId;
    cart.clear();
  } catch (err) {
    error.value = err instanceof ApiError ? err.message : "Checkout failed. Try again.";
  } finally {
    submitting.value = false;
  }
}
</script>

<template>
  <div class="space-y-6">
    <h1 class="text-2xl font-bold text-slate-900">Your Cart</h1>

    <div v-if="orderId" role="status" class="rounded-xl border border-green-200 bg-green-50 p-8 text-center">
      <i class="pi pi-check-circle text-4xl text-green-500" aria-hidden="true" />
      <p class="mt-2 font-semibold text-green-800">Order {{ orderId }} placed!</p>
      <RouterLink :to="{ name: ROUTE_NAMES.products }" class="btn-primary mt-4">
        Continue shopping
      </RouterLink>
    </div>

    <div v-else-if="items.length === 0" class="py-12 text-center text-slate-500">
      <i class="pi pi-shopping-cart text-4xl" aria-hidden="true" />
      <p class="mt-2">Your cart is empty.</p>
      <RouterLink :to="{ name: ROUTE_NAMES.products }" class="btn-primary mt-4">
        Browse products
      </RouterLink>
    </div>

    <div v-else class="grid gap-6 lg:grid-cols-3">
      <ul class="space-y-3 lg:col-span-2">
        <li
          v-for="item in items"
          :key="item.productId"
          class="flex items-center gap-4 rounded-xl border border-slate-200 bg-white p-3"
        >
          <img :src="item.thumbnailUrl" :alt="item.name" class="h-16 w-16 rounded object-cover" />
          <div class="min-w-0 flex-1">
            <p class="truncate font-medium text-slate-800">{{ item.name }}</p>
            <p class="text-sm text-slate-500">{{ formatPrice(item.price) }} each</p>
          </div>
          <QuantityStepper
            :quantity="item.quantity"
            @update="(q) => cart.setQuantity(item.productId, q)"
          />
          <span class="w-20 text-right font-semibold">
            {{ formatPrice(item.price * item.quantity) }}
          </span>
          <button
            type="button"
            class="btn-ghost text-red-500"
            :aria-label="`Remove ${item.name}`"
            @click="cart.removeFromCart(item.productId)"
          >
            <i class="pi pi-trash" aria-hidden="true" />
          </button>
        </li>
      </ul>

      <aside class="h-fit space-y-4 rounded-xl border border-slate-200 bg-white p-5">
        <div class="flex justify-between text-slate-600">
          <span>Items</span><span>{{ totalItems }}</span>
        </div>
        <div class="flex justify-between text-lg font-bold text-slate-900">
          <span>Total</span><span>{{ formatPrice(totalPrice) }}</span>
        </div>
        <button type="button" class="btn-primary w-full" :disabled="submitting" @click="placeOrder">
          <i v-if="submitting" class="pi pi-spin pi-spinner" aria-hidden="true" />
          {{ submitting ? "Processing…" : "Checkout" }}
        </button>
        <p v-if="error" role="alert" class="text-sm text-red-600">{{ error }}</p>
      </aside>
    </div>
  </div>
</template>
