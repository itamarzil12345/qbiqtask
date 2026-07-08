<script setup lang="ts">
/** Skeleton placeholder shown while the product list is loading. */
</script>

<template>
  <div class="overflow-hidden rounded-xl border border-slate-200 bg-white" aria-hidden="true">
    <div class="skeleton aspect-[3/2] rounded-none" />
    <div class="space-y-3 p-4">
      <div class="skeleton h-3 w-16" />
      <div class="skeleton h-4 w-3/4" />
      <div class="skeleton h-3 w-full" />
      <div class="skeleton h-5 w-20" />
    </div>
  </div>
</template>
