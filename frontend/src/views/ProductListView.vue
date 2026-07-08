<script setup lang="ts">
import { computed, onMounted, ref } from "vue";
import FilterBar from "@/components/FilterBar.vue";
import ProductCard from "@/components/ProductCard.vue";
import ProductCardSkeleton from "@/components/ProductCardSkeleton.vue";
import ErrorState from "@/components/ErrorState.vue";
import { storeToRefs } from "pinia";
import FilterConfigPanel from "@/components/FilterConfigPanel.vue";
import { fetchCategories, fetchProducts } from "@/api/products";
import { SORT_OPTIONS } from "@/constants";
import { useAsyncData } from "@/composables/useAsyncData";
import { useSettingsStore } from "@/stores/settings";
import { useUiStore } from "@/stores/ui";
import type { ProductQuery } from "@/types";
import { formatPrice } from "@/utils/format";

const defaultSort = SORT_OPTIONS[0];
const query = ref<ProductQuery>({ sortBy: defaultSort.sortBy, order: defaultSort.order });
const categories = ref<string[]>([]);
const SKELETON_COUNT = 6;

const settingsStore = useSettingsStore();
const { filters: filterSettings } = storeToRefs(settingsStore);
const { editMode } = storeToRefs(useUiStore());

const { data: products, error, loading, run } = useAsyncData(() =>
  fetchProducts(query.value),
);

const visibleCount = computed(() => products.value?.length ?? 0);
const lowestPrice = computed(() => {
  if (!products.value?.length) return null;
  return Math.min(...products.value.map((product) => product.price));
});
const averageRating = computed(() => {
  if (!products.value?.length) return null;
  const ratedProducts = products.value.filter((product) => product.averageRating);
  if (!ratedProducts.length) return null;
  const total = ratedProducts.reduce((sum, product) => sum + (product.averageRating ?? 0), 0);
  return total / ratedProducts.length;
});
const activeBadges = computed(() => {
  const badges: string[] = [];
  if (query.value.name) badges.push(`Search: ${query.value.name}`);
  if (query.value.category) badges.push(query.value.category);
  if (query.value.minPrice !== undefined) badges.push(`From ${formatPrice(query.value.minPrice)}`);
  if (query.value.maxPrice !== undefined) badges.push(`Under ${formatPrice(query.value.maxPrice)}`);
  if (query.value.minRating !== undefined) badges.push(`${query.value.minRating}+ rating`);
  if (query.value.minReviews !== undefined) badges.push(`${query.value.minReviews}+ reviews`);
  return badges;
});

function applyQuery(next: ProductQuery): void {
  query.value = next;
  run();
}

onMounted(async () => {
  settingsStore.load();
  categories.value = await fetchCategories().catch(() => []);
  run();
});
</script>

<template>
  <div class="space-y-8">
    <section
      class="overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm shadow-slate-200/70"
    >
      <div class="grid gap-6 bg-slate-950 px-5 py-6 text-white sm:px-6 lg:grid-cols-[1.3fr_0.7fr]">
        <div class="max-w-3xl">
          <p class="mb-2 text-sm font-semibold uppercase text-cyan-200">Digital marketplace</p>
          <h1 class="text-3xl font-bold leading-tight sm:text-4xl">Digital Products</h1>
          <p class="mt-3 max-w-2xl text-base leading-7 text-slate-300">
            Browse polished e-books, courses, and software tools with sharper filters and
            cleaner product signals.
          </p>
        </div>

        <div class="grid grid-cols-3 gap-3 lg:self-end">
          <div class="rounded-lg border border-white/10 bg-white/10 p-3">
            <p class="text-xs font-medium text-slate-300">Showing</p>
            <p class="mt-1 text-2xl font-bold">{{ visibleCount }}</p>
          </div>
          <div class="rounded-lg border border-white/10 bg-white/10 p-3">
            <p class="text-xs font-medium text-slate-300">Categories</p>
            <p class="mt-1 text-2xl font-bold">{{ categories.length || "-" }}</p>
          </div>
          <div class="rounded-lg border border-white/10 bg-white/10 p-3">
            <p class="text-xs font-medium text-slate-300">From</p>
            <p class="mt-1 text-xl font-bold">
              {{ lowestPrice === null ? "-" : formatPrice(lowestPrice) }}
            </p>
          </div>
        </div>
      </div>
    </section>

    <FilterConfigPanel v-if="editMode" />

    <div class="grid gap-6 lg:grid-cols-[300px_1fr]">
      <FilterBar
        :categories="categories"
        :settings="filterSettings"
        :result-count="loading ? null : visibleCount"
        class="lg:sticky lg:top-24 lg:self-start"
        @change="applyQuery"
      />

      <section class="min-w-0 space-y-5" aria-labelledby="catalog-heading">
        <div
          class="flex flex-col gap-3 rounded-lg border border-slate-200 bg-white px-5 py-4
            shadow-sm shadow-slate-200/70 sm:flex-row sm:items-center sm:justify-between"
        >
          <div>
            <p class="text-sm font-semibold uppercase text-brand-600">Catalog</p>
            <h2 id="catalog-heading" class="text-xl font-bold text-slate-900">
              {{ visibleCount }} {{ visibleCount === 1 ? "product" : "products" }}
            </h2>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <span
              v-if="averageRating !== null"
              class="inline-flex items-center gap-1 rounded-full bg-amber-50 px-3 py-1 text-sm
                font-semibold text-amber-700 ring-1 ring-amber-200"
            >
              <i class="pi pi-star-fill text-xs" aria-hidden="true" />
              {{ averageRating.toFixed(1) }} avg
            </span>
            <span
              v-for="badge in activeBadges"
              :key="badge"
              class="rounded-full bg-slate-100 px-3 py-1 text-sm font-semibold text-slate-700"
            >
              {{ badge }}
            </span>
          </div>
        </div>

        <div v-if="loading" class="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-3">
          <ProductCardSkeleton v-for="n in SKELETON_COUNT" :key="n" />
        </div>

        <ErrorState v-else-if="error" :message="error" @retry="run" />

        <div
          v-else-if="!products?.length"
          class="rounded-lg border border-dashed border-slate-300 bg-white px-6 py-14 text-center"
        >
          <i class="pi pi-search mb-4 text-3xl text-slate-300" aria-hidden="true" />
          <h3 class="text-lg font-bold text-slate-900">No products match these filters</h3>
          <p class="mx-auto mt-2 max-w-md text-sm leading-6 text-slate-500">
            Adjust the price, rating, category, or search terms to broaden the catalog.
          </p>
        </div>

        <div v-else class="grid grid-cols-1 items-stretch gap-5 sm:grid-cols-2 xl:grid-cols-3">
          <ProductCard v-for="product in products" :key="product.id" :product="product" />
        </div>
      </section>
    </div>
  </div>
</template>
