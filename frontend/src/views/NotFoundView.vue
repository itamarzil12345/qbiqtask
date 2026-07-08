<script setup lang="ts">
import { RouterLink } from "vue-router";
import { ROUTE_NAMES } from "@/constants";
</script>

<template>
  <div class="flex flex-col items-center justify-center gap-4 py-24 text-center">
    <p class="text-6xl font-black text-brand-600">404</p>
    <h1 class="text-2xl font-bold text-slate-800">Page not found</h1>
    <p class="text-slate-500">The page you're looking for doesn't exist.</p>
    <RouterLink :to="{ name: ROUTE_NAMES.products }" class="btn-primary">
      <i class="pi pi-home" aria-hidden="true" />
      Back to home
    </RouterLink>
  </div>
</template>
