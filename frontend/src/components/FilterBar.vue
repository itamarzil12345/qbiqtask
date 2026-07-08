<script setup lang="ts">
import { computed, ref, watch } from "vue";
import Select from "primevue/select";
import type { FilterSettings, ProductQuery } from "@/types";
import { SEARCH_DEBOUNCE_MS, SORT_OPTIONS } from "@/constants";

type SortOption = (typeof SORT_OPTIONS)[number];

const ALL_CATEGORY = "All";
const props = defineProps<{
  categories: string[];
  resultCount?: number | null;
  settings: FilterSettings;
}>();
const emit = defineEmits<{ change: [query: ProductQuery] }>();

const name = ref("");
const category = ref(ALL_CATEGORY);
const minPrice = ref<number | string | null>(null);
const maxPrice = ref<number | string | null>(null);
const minRating = ref<number | null>(null);
const minReviews = ref<number | null>(null);
const sort = ref<SortOption | null>(SORT_OPTIONS[0]);
const sortOptions = [...SORT_OPTIONS];

const categoryOptions = computed(() => [ALL_CATEGORY, ...props.categories]);
const ratingOptions = [
  { label: "Any", value: null },
  { label: "4+", value: 4 },
  { label: "4.5+", value: 4.5 },
  { label: "5", value: 5 },
];
const reviewOptions = [
  { label: "Any", value: null },
  { label: "1+", value: 1 },
  { label: "2+", value: 2 },
];

const activeFilterCount = computed(() => {
  return [
    name.value.trim(),
    category.value !== ALL_CATEGORY,
    toQueryNumber(minPrice.value) !== undefined,
    toQueryNumber(maxPrice.value) !== undefined,
    minRating.value !== null,
    minReviews.value !== null,
  ].filter(Boolean).length;
});
const resultLabel = computed(() => {
  if (props.resultCount === null || props.resultCount === undefined) return "Products";
  return `${props.resultCount} ${props.resultCount === 1 ? "product" : "products"}`;
});

function toQueryNumber(value: number | string | null): number | undefined {
  if (value === null || value === "") return undefined;
  const parsed = Number(value);
  return Number.isFinite(parsed) ? parsed : undefined;
}

function emitChange(): void {
  // Only apply filters that the admin has enabled for view mode.
  const s = props.settings;
  emit("change", {
    name: s.searchByName && name.value.trim() ? name.value.trim() : undefined,
    category:
      s.filterByCategory && category.value !== ALL_CATEGORY ? category.value : undefined,
    minPrice: s.priceRange ? toQueryNumber(minPrice.value) : undefined,
    maxPrice: s.priceRange ? toQueryNumber(maxPrice.value) : undefined,
    minRating: s.ratingFilter ? (minRating.value ?? undefined) : undefined,
    minReviews: s.reviewsFilter ? (minReviews.value ?? undefined) : undefined,
    sortBy: s.sortOptions ? sort.value?.sortBy : SORT_OPTIONS[0].sortBy,
    order: s.sortOptions ? sort.value?.order : SORT_OPTIONS[0].order,
  });
}

let suppressEmit = false;
function resetFilters(): void {
  suppressEmit = true;
  name.value = "";
  category.value = ALL_CATEGORY;
  minPrice.value = null;
  maxPrice.value = null;
  minRating.value = null;
  minReviews.value = null;
  sort.value = SORT_OPTIONS[0];
  suppressEmit = false;
  emitChange();
}

let timer: ReturnType<typeof setTimeout> | undefined;
watch(name, () => {
  if (suppressEmit) return;
  if (timer) clearTimeout(timer);
  timer = setTimeout(emitChange, SEARCH_DEBOUNCE_MS);
});
watch([category, minPrice, maxPrice, minRating, minReviews, sort], () => {
  if (!suppressEmit) emitChange();
});
// Re-run the query when the admin changes which filters are visible.
watch(() => props.settings, () => emitChange(), { deep: true });
</script>

<template>
  <aside
    class="overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm shadow-slate-200/70"
    aria-label="Product filters"
  >
    <div class="border-b border-slate-200 bg-slate-900 px-5 py-4 text-white">
      <div class="flex items-center justify-between gap-3">
        <div>
          <p class="text-xs font-semibold uppercase text-cyan-200">Refine catalog</p>
          <h2 class="text-lg font-semibold">{{ resultLabel }}</h2>
        </div>
        <button
          type="button"
          class="inline-flex h-9 items-center justify-center gap-2 rounded-lg border border-white/15
            px-3 text-sm font-medium text-white transition hover:bg-white/10 disabled:opacity-40"
          :disabled="activeFilterCount === 0"
          @click="resetFilters"
        >
          <i class="pi pi-filter-slash" aria-hidden="true" />
          <span>Clear</span>
        </button>
      </div>
    </div>

    <div class="space-y-5 p-5">
      <label v-if="settings.searchByName" class="block">
        <span class="mb-2 block text-sm font-semibold text-slate-800">Search</span>
        <span class="relative block">
          <i
            class="pi pi-search absolute left-3 top-1/2 -translate-y-1/2 text-slate-400"
            aria-hidden="true"
          />
          <input
            v-model="name"
            type="search"
            placeholder="Course, ebook, tool..."
            aria-label="Search products by name"
            class="h-11 w-full rounded-lg border border-slate-300 bg-white pl-10 pr-3 text-sm
              text-slate-900 shadow-sm transition placeholder:text-slate-400
              focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20"
          />
        </span>
      </label>

      <div v-if="settings.filterByCategory">
        <div class="mb-2 flex items-center justify-between">
          <span class="text-sm font-semibold text-slate-800">Category</span>
          <span class="text-xs font-medium text-slate-400">{{ categoryOptions.length }} options</span>
        </div>
        <div class="grid grid-cols-2 gap-2">
          <button
            v-for="option in categoryOptions"
            :key="option"
            type="button"
            class="inline-flex h-10 items-center justify-center rounded-lg border px-3 text-sm
              font-medium transition"
            :class="
              category === option
                ? 'border-slate-900 bg-slate-900 text-white shadow-sm'
                : 'border-slate-200 bg-slate-50 text-slate-700 hover:border-slate-300 hover:bg-white'
            "
            @click="category = option"
          >
            {{ option }}
          </button>
        </div>
      </div>

      <div v-if="settings.priceRange">
        <span class="mb-2 block text-sm font-semibold text-slate-800">Price range</span>
        <div class="grid grid-cols-2 gap-2">
          <label class="relative block">
            <span class="sr-only">Minimum price</span>
            <span
              class="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-sm
                font-semibold text-slate-400"
            >
              $
            </span>
            <input
              v-model.number="minPrice"
              type="number"
              min="0"
              inputmode="decimal"
              placeholder="Min"
              class="h-10 w-full rounded-lg border border-slate-300 bg-white pl-7 pr-3 text-sm
                text-slate-900 shadow-sm focus:border-brand-500 focus:ring-2
                focus:ring-brand-500/20"
            />
          </label>
          <label class="relative block">
            <span class="sr-only">Maximum price</span>
            <span
              class="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-sm
                font-semibold text-slate-400"
            >
              $
            </span>
            <input
              v-model.number="maxPrice"
              type="number"
              min="0"
              inputmode="decimal"
              placeholder="Max"
              class="h-10 w-full rounded-lg border border-slate-300 bg-white pl-7 pr-3 text-sm
                text-slate-900 shadow-sm focus:border-brand-500 focus:ring-2
                focus:ring-brand-500/20"
            />
          </label>
        </div>
      </div>

      <div v-if="settings.ratingFilter">
        <span class="mb-2 block text-sm font-semibold text-slate-800">Rating</span>
        <div class="grid grid-cols-4 gap-2">
          <button
            v-for="option in ratingOptions"
            :key="option.label"
            type="button"
            class="inline-flex h-10 items-center justify-center gap-1 rounded-lg border px-2
              text-sm font-semibold transition"
            :class="
              minRating === option.value
                ? 'border-amber-300 bg-amber-50 text-amber-700'
                : 'border-slate-200 bg-slate-50 text-slate-600 hover:border-amber-200 hover:bg-white'
            "
            @click="minRating = option.value"
          >
            <i v-if="option.value !== null" class="pi pi-star-fill text-xs" aria-hidden="true" />
            <span>{{ option.label }}</span>
          </button>
        </div>
      </div>

      <div v-if="settings.reviewsFilter">
        <span class="mb-2 block text-sm font-semibold text-slate-800">Reviews</span>
        <div class="grid grid-cols-3 gap-2">
          <button
            v-for="option in reviewOptions"
            :key="option.label"
            type="button"
            class="inline-flex h-10 items-center justify-center gap-1 rounded-lg border px-2
              text-sm font-semibold transition"
            :class="
              minReviews === option.value
                ? 'border-emerald-300 bg-emerald-50 text-emerald-700'
                : 'border-slate-200 bg-slate-50 text-slate-600 hover:border-emerald-200 hover:bg-white'
            "
            @click="minReviews = option.value"
          >
            <i v-if="option.value !== null" class="pi pi-comment text-xs" aria-hidden="true" />
            <span>{{ option.label }}</span>
          </button>
        </div>
      </div>

      <label v-if="settings.sortOptions" class="block">
        <span class="mb-2 block text-sm font-semibold text-slate-800">Sort</span>
        <Select
          v-model="sort"
          :options="sortOptions"
          option-label="label"
          aria-label="Sort products"
          class="w-full"
        />
      </label>
    </div>
  </aside>
</template>
