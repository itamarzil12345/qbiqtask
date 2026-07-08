<script setup lang="ts">
import { computed, onMounted, ref } from "vue";
import { RouterLink, useRouter } from "vue-router";
import { storeToRefs } from "pinia";
import Button from "primevue/button";
import ReviewList from "@/components/ReviewList.vue";
import ErrorState from "@/components/ErrorState.vue";
import ProductEditForm from "@/components/ProductEditForm.vue";
import { fetchProduct } from "@/api/products";
import { useAsyncData } from "@/composables/useAsyncData";
import { useCartStore } from "@/stores/cart";
import { useUiStore } from "@/stores/ui";
import { ROUTE_NAMES } from "@/constants";
import type { Product } from "@/types";
import { formatPrice } from "@/utils/format";

const props = defineProps<{ id: string }>();
const cart = useCartStore();
const router = useRouter();
const added = ref(false);
const { editMode } = storeToRefs(useUiStore());

const { data: product, error, loading, run } = useAsyncData(() => fetchProduct(props.id));

const reviewCount = computed(() => product.value?.reviews.length ?? 0);
const averageRating = computed(() => {
  if (!product.value || reviewCount.value === 0) return 0;
  if (product.value.averageRating !== undefined) return product.value.averageRating;
  const total = product.value.reviews.reduce((sum, review) => sum + review.rating, 0);
  return total / reviewCount.value;
});
const filledStars = computed(() => Math.round(averageRating.value));
const categoryTone = computed(() => {
  const category = product.value?.category.toLowerCase() ?? "";
  if (category.includes("course")) return "bg-cyan-50 text-cyan-700 ring-cyan-200";
  if (category.includes("software")) return "bg-emerald-50 text-emerald-700 ring-emerald-200";
  return "bg-amber-50 text-amber-700 ring-amber-200";
});
const productStats = computed(() => {
  if (!product.value) return [];
  return [
    { icon: "pi pi-tag", label: "Category", value: product.value.category },
    { icon: "pi pi-star-fill", label: "Rating", value: `${averageRating.value.toFixed(1)} / 5` },
    {
      icon: "pi pi-comments",
      label: "Reviews",
      value: `${reviewCount.value} ${reviewCount.value === 1 ? "review" : "reviews"}`,
    },
  ];
});

function addToCart(): void {
  if (!product.value) return;
  cart.addToCart(product.value);
  added.value = true;
  setTimeout(() => (added.value = false), 1500);
}

function onProductSaved(updated: Product): void {
  product.value = updated;
}

async function onProductDeleted(deleted: Product): Promise<void> {
  cart.removeFromCart(deleted.id);
  product.value = null;
  await router.push({ name: ROUTE_NAMES.products });
}

onMounted(run);
</script>

<template>
  <div class="space-y-6">
    <RouterLink :to="{ name: ROUTE_NAMES.products }" class="btn-ghost -ml-3">
      <i class="pi pi-arrow-left" aria-hidden="true" />
      Back to products
    </RouterLink>

    <div v-if="loading" class="grid gap-6 lg:grid-cols-[1.05fr_0.95fr]">
      <div class="skeleton aspect-[4/3] rounded-lg" />
      <div class="rounded-lg border border-slate-200 bg-white p-6">
        <div class="skeleton h-5 w-28" />
        <div class="mt-4 skeleton h-10 w-3/4" />
        <div class="mt-4 skeleton h-7 w-36" />
        <div class="mt-6 skeleton h-24 w-full" />
      </div>
    </div>

    <ErrorState v-else-if="error" :message="error" @retry="run" />

    <article v-else-if="product" class="space-y-8">
      <section class="grid gap-6 lg:grid-cols-[1.05fr_0.95fr]">
        <div
          class="relative overflow-hidden rounded-lg border border-slate-200 bg-slate-100 shadow-sm
            shadow-slate-200/70"
        >
          <img
            :src="product.thumbnailUrl"
            :alt="product.name"
            class="aspect-[4/3] h-full w-full object-cover"
          />
          <div class="absolute inset-x-0 bottom-0 h-32 bg-gradient-to-t from-slate-950/70 to-transparent" />
          <div class="absolute bottom-4 left-4 right-4 flex flex-wrap items-center justify-between gap-3">
            <span class="rounded-full px-3 py-1 text-sm font-bold ring-1" :class="categoryTone">
              {{ product.category }}
            </span>
            <span
              class="inline-flex items-center gap-2 rounded-full bg-white/95 px-3 py-1.5 text-sm
                font-bold text-slate-900 shadow-sm"
            >
              <i class="pi pi-star-fill text-amber-400" aria-hidden="true" />
              {{ averageRating.toFixed(1) }}
            </span>
          </div>
        </div>

        <div
          v-if="!editMode"
          class="flex flex-col rounded-lg border border-slate-200 bg-white p-5 shadow-sm
            shadow-slate-200/70 sm:p-6"
        >
          <div class="flex flex-wrap items-center gap-2">
            <span class="rounded-full px-3 py-1 text-xs font-bold ring-1" :class="categoryTone">
              {{ product.category }}
            </span>
            <span class="inline-flex items-center gap-1 text-sm font-semibold text-slate-500">
              <span class="inline-flex gap-0.5" aria-hidden="true">
                <i
                  v-for="star in 5"
                  :key="star"
                  class="pi pi-star-fill text-xs"
                  :class="star <= filledStars ? 'text-amber-400' : 'text-slate-200'"
                />
              </span>
              {{ reviewCount }} {{ reviewCount === 1 ? "review" : "reviews" }}
            </span>
          </div>

          <h1 class="mt-4 text-3xl font-bold leading-tight text-slate-950 sm:text-4xl">
            {{ product.name }}
          </h1>
          <p class="mt-4 text-lg font-medium leading-8 text-slate-600">
            {{ product.shortDescription }}
          </p>

          <div class="mt-6 flex flex-wrap items-end justify-between gap-4 border-y border-slate-200 py-5">
            <div>
              <p class="text-sm font-semibold uppercase text-slate-400">Price</p>
              <p class="mt-1 text-4xl font-bold text-slate-950">
                {{ formatPrice(product.price) }}
              </p>
            </div>
            <Button
              :label="added ? 'Added to cart' : 'Add to cart'"
              :icon="added ? 'pi pi-check' : 'pi pi-shopping-cart'"
              :severity="added ? 'success' : 'primary'"
              class="w-full sm:w-auto"
              @click="addToCart"
            />
          </div>

          <dl class="mt-5 grid gap-3 sm:grid-cols-3">
            <div
              v-for="stat in productStats"
              :key="stat.label"
              class="rounded-lg border border-slate-200 bg-slate-50 p-3"
            >
              <dt class="flex items-center gap-2 text-xs font-semibold uppercase text-slate-500">
                <i :class="stat.icon" aria-hidden="true" />
                {{ stat.label }}
              </dt>
              <dd class="mt-2 text-sm font-bold text-slate-900">{{ stat.value }}</dd>
            </div>
          </dl>
        </div>
        <ProductEditForm
          v-else
          :product="product"
          @saved="onProductSaved"
          @deleted="onProductDeleted"
        />
      </section>

      <section class="grid gap-6 lg:grid-cols-[0.85fr_1.15fr]">
        <div class="rounded-lg border border-slate-200 bg-white p-5 shadow-sm shadow-slate-200/70">
          <p class="text-sm font-semibold uppercase text-brand-600">Overview</p>
          <h2 class="mt-1 text-xl font-bold text-slate-900">Product details</h2>
          <p class="mt-4 leading-7 text-slate-600">{{ product.longDescription }}</p>
        </div>

        <ReviewList :reviews="product.reviews" />
      </section>
    </article>
  </div>
</template>
