/** Global store for which filters end users see (configured in edit mode). */
import { defineStore } from "pinia";
import { ref } from "vue";
import type { FilterSettings } from "@/types";
import { fetchFilterSettings, saveFilterSettings } from "@/api/settings";

const DEFAULTS: FilterSettings = {
  searchByName: true,
  filterByCategory: true,
  priceRange: true,
  ratingFilter: true,
  reviewsFilter: true,
  sortOptions: true,
};

export const useSettingsStore = defineStore("settings", () => {
  const filters = ref<FilterSettings>({ ...DEFAULTS });
  const loaded = ref(false);

  async function load(): Promise<void> {
    if (loaded.value) return;
    try {
      filters.value = await fetchFilterSettings();
    } catch {
      /* keep defaults when the API is unreachable */
    }
    loaded.value = true;
  }

  async function update(next: FilterSettings): Promise<void> {
    filters.value = next; // optimistic
    try {
      filters.value = await saveFilterSettings(next);
    } catch {
      /* keep the optimistic value on failure */
    }
  }

  return { filters, loaded, load, update };
});
