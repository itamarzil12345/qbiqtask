<script setup lang="ts">
import { RouterLink } from "vue-router";
import { storeToRefs } from "pinia";
import { useCartStore } from "@/stores/cart";
import { ROUTE_NAMES } from "@/constants";

const { totalItems } = storeToRefs(useCartStore());
</script>

<template>
  <header class="sticky top-0 z-10 border-b border-slate-200 bg-white/90 backdrop-blur">
    <div class="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
      <RouterLink
        :to="{ name: ROUTE_NAMES.products }"
        class="flex items-center gap-2 text-lg font-bold text-brand-600"
      >
        <i class="pi pi-shopping-bag" aria-hidden="true" />
        <span>Mini Shop</span>
      </RouterLink>

      <RouterLink
        :to="{ name: ROUTE_NAMES.cart }"
        class="relative btn-ghost"
        aria-label="View shopping cart"
      >
        <i class="pi pi-shopping-cart text-xl" aria-hidden="true" />
        <span class="hidden sm:inline">Cart</span>
        <span
          v-if="totalItems > 0"
          class="absolute -right-1 -top-1 flex h-5 min-w-5 items-center justify-center
            rounded-full bg-brand-600 px-1 text-xs font-bold text-white"
          aria-live="polite"
        >
          {{ totalItems }}
        </span>
      </RouterLink>
    </div>
  </header>
</template>
