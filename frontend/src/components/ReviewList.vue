<script setup lang="ts">
import Rating from "primevue/rating";
import type { ProductReview } from "@/types";

defineProps<{ reviews: ProductReview[] }>();
</script>

<template>
  <section aria-labelledby="reviews-heading">
    <h2 id="reviews-heading" class="mb-3 text-lg font-semibold text-slate-800">
      Reviews ({{ reviews.length }})
    </h2>
    <p v-if="reviews.length === 0" class="text-sm text-slate-500">
      No reviews yet.
    </p>
    <ul v-else class="space-y-3">
      <li
        v-for="review in reviews"
        :key="review.id"
        class="rounded-lg border border-slate-200 bg-white p-4"
      >
        <div class="mb-1 flex items-center justify-between">
          <span class="font-medium text-slate-800">{{ review.author }}</span>
          <Rating :model-value="review.rating" readonly :stars="5" />
        </div>
        <p class="text-sm text-slate-600">{{ review.comment }}</p>
      </li>
    </ul>
  </section>
</template>
