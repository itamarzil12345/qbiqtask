<script setup lang="ts">
import { computed } from "vue";
import { RouterLink } from "vue-router";
import type { ProductSummary } from "@/types";
import { ROUTE_NAMES } from "@/constants";
import { formatPrice } from "@/utils/format";

const props = defineProps<{ product: ProductSummary }>();

const rating = computed(() => props.product.averageRating ?? 0);
const reviewCount = computed(() => props.product.reviewCount ?? 0);
const filledStars = computed(() => Math.round(rating.value));
const reviewLabel = computed(() => {
  if (reviewCount.value === 0) return "No reviews";
  return `${reviewCount.value} ${reviewCount.value === 1 ? "review" : "reviews"}`;
});
const categoryTone = computed(() => {
  const category = props.product.category.toLowerCase();
  if (category.includes("course")) return "bg-cyan-50 text-cyan-700 ring-cyan-200";
  if (category.includes("software")) return "bg-emerald-50 text-emerald-700 ring-emerald-200";
  return "bg-amber-50 text-amber-700 ring-amber-200";
});
</script>

<template>
  <RouterLink
    :to="{ name: ROUTE_NAMES.productDetails, params: { id: product.id } }"
    class="group flex h-full flex-col overflow-hidden rounded-lg border border-slate-200 bg-white
      shadow-sm shadow-slate-200/70 transition duration-200 hover:-translate-y-0.5
      hover:border-slate-300 hover:shadow-xl hover:shadow-slate-200/80"
  >
    <div class="relative aspect-[4/3] overflow-hidden bg-slate-100">
      <img
        :src="product.thumbnailUrl"
        :alt="product.name"
        loading="lazy"
        class="h-full w-full object-cover transition duration-500 group-hover:scale-105"
      />
      <div class="absolute inset-x-0 bottom-0 h-24 bg-gradient-to-t from-slate-950/60 to-transparent" />
      <span
        class="absolute left-3 top-3 rounded-full px-3 py-1 text-xs font-bold ring-1"
        :class="categoryTone"
      >
        {{ product.category }}
      </span>
      <span
        class="absolute bottom-3 left-3 inline-flex items-center gap-1 rounded-full bg-white/95 px-2.5
          py-1 text-xs font-bold text-slate-800 shadow-sm"
      >
        <i class="pi pi-star-fill text-amber-400" aria-hidden="true" />
        {{ rating.toFixed(1) }}
      </span>
    </div>

    <div class="flex flex-1 flex-col p-4">
      <div class="mb-3 flex items-start justify-between gap-3">
        <h3 class="text-base font-bold leading-snug text-slate-900">
          {{ product.name }}
        </h3>
        <span class="shrink-0 rounded-lg bg-slate-900 px-2.5 py-1 text-sm font-bold text-white">
          {{ formatPrice(product.price) }}
        </span>
      </div>

      <p class="line-clamp-2 flex-1 text-sm leading-6 text-slate-600">
        {{ product.shortDescription }}
      </p>

      <div class="mt-4 flex items-center justify-between gap-3 border-t border-slate-100 pt-4">
        <span class="inline-flex items-center gap-1.5 text-sm text-slate-500">
          <span class="inline-flex gap-0.5" aria-hidden="true">
            <i
              v-for="star in 5"
              :key="star"
              class="pi pi-star-fill text-xs"
              :class="star <= filledStars ? 'text-amber-400' : 'text-slate-200'"
            />
          </span>
          <span>{{ reviewLabel }}</span>
        </span>
        <span
          class="inline-flex items-center gap-2 text-sm font-bold text-brand-600 transition
            group-hover:text-brand-700"
        >
          View
          <i class="pi pi-arrow-right text-xs transition group-hover:translate-x-0.5" aria-hidden="true" />
        </span>
      </div>
    </div>
  </RouterLink>
</template>
