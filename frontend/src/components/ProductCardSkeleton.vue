<script setup lang="ts">
/** Skeleton placeholder shown while the product list is loading. */
</script>

<template>
  <div
    class="overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm shadow-slate-200/70"
    aria-hidden="true"
  >
    <div class="skeleton aspect-[4/3] rounded-none" />
    <div class="space-y-4 p-4">
      <div class="flex items-start justify-between gap-3">
        <div class="skeleton h-5 w-2/3" />
        <div class="skeleton h-7 w-20 rounded-lg" />
      </div>
      <div class="space-y-2">
        <div class="skeleton h-3 w-full" />
        <div class="skeleton h-3 w-5/6" />
      </div>
      <div class="flex items-center justify-between border-t border-slate-100 pt-4">
        <div class="skeleton h-4 w-28" />
        <div class="skeleton h-4 w-12" />
      </div>
    </div>
  </div>
</template>
