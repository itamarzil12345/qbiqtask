<script setup lang="ts">
import type { ProductReview } from "@/types";

defineProps<{ reviews: ProductReview[] }>();
</script>

<template>
  <section
    class="rounded-lg border border-slate-200 bg-white p-5 shadow-sm shadow-slate-200/70"
    aria-labelledby="reviews-heading"
  >
    <div class="mb-4 flex items-center justify-between gap-3">
      <div>
        <p class="text-sm font-semibold uppercase text-brand-600">Customer signal</p>
        <h2 id="reviews-heading" class="text-xl font-bold text-slate-900">
          Reviews ({{ reviews.length }})
        </h2>
      </div>
      <span
        class="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-amber-50 text-amber-500
          ring-1 ring-amber-200"
      >
        <i class="pi pi-star-fill" aria-hidden="true" />
      </span>
    </div>

    <p v-if="reviews.length === 0" class="rounded-lg bg-slate-50 p-4 text-sm text-slate-500">
      No reviews yet.
    </p>

    <ul v-else class="space-y-3">
      <li
        v-for="review in reviews"
        :key="review.id"
        class="rounded-lg border border-slate-200 bg-slate-50 p-4"
      >
        <div class="mb-3 flex flex-wrap items-center justify-between gap-3">
          <span class="font-bold text-slate-900">{{ review.author }}</span>
          <span class="inline-flex items-center gap-1" :aria-label="`${review.rating} out of 5 stars`">
            <i
              v-for="star in 5"
              :key="star"
              class="pi pi-star-fill text-sm"
              :class="star <= review.rating ? 'text-amber-400' : 'text-slate-200'"
              aria-hidden="true"
            />
          </span>
        </div>
        <p class="text-sm leading-6 text-slate-600">{{ review.comment }}</p>
      </li>
    </ul>
  </section>
</template>
