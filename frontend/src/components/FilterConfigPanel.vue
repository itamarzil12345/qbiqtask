<script setup lang="ts">
import { storeToRefs } from "pinia";
import { useSettingsStore } from "@/stores/settings";
import type { FilterSettings } from "@/types";

const store = useSettingsStore();
const { filters } = storeToRefs(store);

const OPTIONS: { key: keyof FilterSettings; label: string }[] = [
  { key: "searchByName", label: "Search by name" },
  { key: "filterByCategory", label: "Category" },
  { key: "priceRange", label: "Price range" },
  { key: "ratingFilter", label: "Rating" },
  { key: "reviewsFilter", label: "Reviews" },
  { key: "sortOptions", label: "Sort options" },
];

function toggle(key: keyof FilterSettings, event: Event): void {
  const checked = (event.target as HTMLInputElement).checked;
  store.update({ ...filters.value, [key]: checked });
}
</script>

<template>
  <section
    class="rounded-lg border border-amber-300 bg-amber-50 p-4 shadow-sm shadow-amber-200/50"
    aria-label="Edit mode: configure the filters end users can see"
  >
    <div class="mb-1 flex items-center gap-2 text-amber-800">
      <i class="pi pi-sliders-h" aria-hidden="true" />
      <h2 class="text-sm font-bold uppercase">Edit mode · visible filters</h2>
    </div>
    <p class="mb-3 text-xs text-amber-700">
      Choose which filters end users see in view mode. Changes save instantly.
    </p>
    <div class="grid grid-cols-2 gap-2 sm:grid-cols-3">
      <label
        v-for="option in OPTIONS"
        :key="option.key"
        class="flex cursor-pointer items-center gap-2 rounded-md bg-white/70 px-3 py-2 text-sm
          font-medium text-slate-700"
      >
        <input
          type="checkbox"
          class="h-4 w-4 accent-brand-600"
          :checked="filters[option.key]"
          @change="toggle(option.key, $event)"
        />
        {{ option.label }}
      </label>
    </div>
  </section>
</template>
