<script setup lang="ts">
import { RouterLink } from "vue-router";
import type { ProductSummary } from "@/types";
import { ROUTE_NAMES } from "@/constants";
import { formatPrice } from "@/utils/format";

defineProps<{ product: ProductSummary }>();
</script>

<template>
  <RouterLink
    :to="{ name: ROUTE_NAMES.productDetails, params: { id: product.id } }"
    class="group flex flex-col overflow-hidden rounded-xl border border-slate-200
      bg-white shadow-sm transition hover:shadow-md"
  >
    <div class="aspect-[3/2] overflow-hidden bg-slate-100">
      <img
        :src="product.thumbnailUrl"
        :alt="product.name"
        loading="lazy"
        class="h-full w-full object-cover transition duration-300 group-hover:scale-105"
      />
    </div>
    <div class="flex flex-1 flex-col gap-1 p-4">
      <span class="text-xs font-medium uppercase tracking-wide text-brand-600">
        {{ product.category }}
      </span>
      <h3 class="font-semibold text-slate-800">{{ product.name }}</h3>
      <p class="line-clamp-2 flex-1 text-sm text-slate-500">
        {{ product.shortDescription }}
      </p>
      <span class="mt-2 text-lg font-bold text-slate-900">
        {{ formatPrice(product.price) }}
      </span>
    </div>
  </RouterLink>
</template>
