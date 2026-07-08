<script setup lang="ts">
import { ref, watch } from "vue";
import Select from "primevue/select";
import type { ProductQuery } from "@/types";
import { SEARCH_DEBOUNCE_MS, SORT_OPTIONS } from "@/constants";

const props = defineProps<{ categories: string[] }>();
const emit = defineEmits<{ change: [query: ProductQuery] }>();

const name = ref("");
const category = ref<string | null>(null);
const sort = ref<(typeof SORT_OPTIONS)[number] | null>(null);
const sortOptions = [...SORT_OPTIONS];

const categoryOptions = () => ["All categories", ...props.categories];

function emitChange(): void {
  emit("change", {
    name: name.value.trim() || undefined,
    category: category.value && category.value !== "All categories" ? category.value : undefined,
    sortBy: sort.value?.sortBy,
    order: sort.value?.order,
  });
}

let timer: ReturnType<typeof setTimeout>;
watch(name, () => {
  clearTimeout(timer);
  timer = setTimeout(emitChange, SEARCH_DEBOUNCE_MS);
});
watch([category, sort], emitChange);
</script>

<template>
  <div class="grid grid-cols-1 gap-3 sm:grid-cols-3">
    <div class="relative">
      <i
        class="pi pi-search absolute left-3 top-1/2 -translate-y-1/2 text-slate-400"
        aria-hidden="true"
      />
      <input
        v-model="name"
        type="search"
        placeholder="Search products…"
        aria-label="Search products by name"
        class="w-full rounded-lg border border-slate-300 py-2 pl-10 pr-3
          focus:border-brand-500"
      />
    </div>

    <Select
      v-model="category"
      :options="categoryOptions()"
      placeholder="All categories"
      aria-label="Filter by category"
      class="w-full"
    />

    <Select
      v-model="sort"
      :options="sortOptions"
      option-label="label"
      placeholder="Sort by…"
      aria-label="Sort products"
      class="w-full"
    />
  </div>
</template>
