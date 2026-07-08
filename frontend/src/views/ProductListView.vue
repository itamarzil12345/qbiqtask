<script setup lang="ts">
import { onMounted, ref } from "vue";
import FilterBar from "@/components/FilterBar.vue";
import ProductCard from "@/components/ProductCard.vue";
import ProductCardSkeleton from "@/components/ProductCardSkeleton.vue";
import ErrorState from "@/components/ErrorState.vue";
import { fetchCategories, fetchProducts } from "@/api/products";
import { useAsyncData } from "@/composables/useAsyncData";
import type { ProductQuery } from "@/types";

const query = ref<ProductQuery>({});
const categories = ref<string[]>([]);
const SKELETON_COUNT = 8;

const { data: products, error, loading, run } = useAsyncData(() =>
  fetchProducts(query.value),
);

function applyQuery(next: ProductQuery): void {
  query.value = next;
  run();
}

onMounted(async () => {
  categories.value = await fetchCategories().catch(() => []);
  run();
});
</script>

<template>
  <div class="space-y-6">
    <div>
      <h1 class="text-2xl font-bold text-slate-900">Digital Products</h1>
      <p class="text-slate-500">Browse e-books, software and online courses.</p>
    </div>

    <FilterBar :categories="categories" @change="applyQuery" />

    <div v-if="loading" class="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
      <ProductCardSkeleton v-for="n in SKELETON_COUNT" :key="n" />
    </div>

    <ErrorState v-else-if="error" :message="error" @retry="run" />

    <p v-else-if="!products?.length" class="py-12 text-center text-slate-500">
      No products match your filters.
    </p>

    <div v-else class="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
      <ProductCard v-for="product in products" :key="product.id" :product="product" />
    </div>
  </div>
</template>
