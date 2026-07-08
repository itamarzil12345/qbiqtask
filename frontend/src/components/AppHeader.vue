<script setup lang="ts">
import { RouterLink } from "vue-router";
import { storeToRefs } from "pinia";
import ModeToggle from "@/components/ModeToggle.vue";
import { useCartStore } from "@/stores/cart";
import { ROUTE_NAMES } from "@/constants";

const { totalItems } = storeToRefs(useCartStore());
</script>

<template>
  <header class="sticky top-0 z-10 border-b border-slate-200 bg-white/85 backdrop-blur-xl">
    <div class="mx-auto flex max-w-7xl items-center justify-between px-4 py-3 sm:px-6 lg:px-8">
      <RouterLink
        :to="{ name: ROUTE_NAMES.products }"
        class="flex items-center gap-3 text-slate-950"
      >
        <span
          class="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-slate-950
            text-white shadow-sm"
        >
          <i class="pi pi-shopping-bag" aria-hidden="true" />
        </span>
        <span>
          <span class="block text-lg font-bold leading-5">Mini Shop</span>
          <span class="hidden text-xs font-semibold uppercase text-slate-400 sm:block">
            Digital catalog
          </span>
        </span>
      </RouterLink>

      <div class="flex items-center gap-3">
        <ModeToggle />
        <RouterLink
          :to="{ name: ROUTE_NAMES.cart }"
          class="relative inline-flex h-10 items-center gap-2 rounded-lg border border-slate-200
            bg-white px-3 font-semibold text-slate-700 shadow-sm transition hover:border-slate-300
            hover:bg-slate-50"
          aria-label="View shopping cart"
        >
          <i class="pi pi-shopping-cart text-lg" aria-hidden="true" />
          <span class="hidden sm:inline">Cart</span>
          <span
            v-if="totalItems > 0"
            class="absolute -right-2 -top-2 flex h-5 min-w-5 items-center justify-center rounded-full
              bg-brand-600 px-1 text-xs font-bold text-white ring-2 ring-white"
            aria-live="polite"
          >
            {{ totalItems }}
          </span>
        </RouterLink>
      </div>
    </div>
  </header>
</template>
