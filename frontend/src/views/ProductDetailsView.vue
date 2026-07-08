<script setup lang="ts">
import { onMounted, ref } from "vue";
import { RouterLink } from "vue-router";
import Button from "primevue/button";
import ReviewList from "@/components/ReviewList.vue";
import ErrorState from "@/components/ErrorState.vue";
import { fetchProduct } from "@/api/products";
import { useAsyncData } from "@/composables/useAsyncData";
import { useCartStore } from "@/stores/cart";
import { ROUTE_NAMES } from "@/constants";
import { formatPrice } from "@/utils/format";

const props = defineProps<{ id: string }>();
const cart = useCartStore();
const added = ref(false);

const { data: product, error, loading, run } = useAsyncData(() => fetchProduct(props.id));

function addToCart(): void {
  if (!product.value) return;
  cart.addToCart(product.value);
  added.value = true;
  setTimeout(() => (added.value = false), 1500);
}

onMounted(run);
</script>

<template>
  <div class="space-y-6">
    <RouterLink :to="{ name: ROUTE_NAMES.products }" class="btn-ghost -ml-3">
      <i class="pi pi-arrow-left" aria-hidden="true" />
      Back to Products
    </RouterLink>

    <div v-if="loading" class="grid gap-8 md:grid-cols-2">
      <div class="skeleton aspect-[3/2]" />
      <div class="space-y-4">
        <div class="skeleton h-8 w-2/3" />
        <div class="skeleton h-6 w-24" />
        <div class="skeleton h-24 w-full" />
      </div>
    </div>

    <ErrorState v-else-if="error" :message="error" @retry="run" />

    <article v-else-if="product" class="grid gap-8 md:grid-cols-2">
      <img
        :src="product.thumbnailUrl"
        :alt="product.name"
        class="w-full rounded-xl border border-slate-200 object-cover"
      />
      <div class="space-y-4">
        <span class="text-sm font-medium uppercase tracking-wide text-brand-600">
          {{ product.category }}
        </span>
        <h1 class="text-3xl font-bold text-slate-900">{{ product.name }}</h1>
        <p class="text-2xl font-bold text-slate-900">{{ formatPrice(product.price) }}</p>
        <p class="font-medium text-slate-700">{{ product.shortDescription }}</p>
        <p class="text-slate-600">{{ product.longDescription }}</p>
        <Button
          :label="added ? 'Added to cart ✓' : 'Add to Cart'"
          icon="pi pi-shopping-cart"
          :severity="added ? 'success' : 'primary'"
          @click="addToCart"
        />
      </div>
      <div class="md:col-span-2">
        <ReviewList :reviews="product.reviews" />
      </div>
    </article>
  </div>
</template>
