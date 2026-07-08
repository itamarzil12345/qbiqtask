<script setup lang="ts">
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/ui";

const ui = useUiStore();
const { editMode } = storeToRefs(ui);

const MODES = [
  { label: "View", value: false, icon: "pi pi-eye" },
  { label: "Edit", value: true, icon: "pi pi-pencil" },
] as const;
</script>

<template>
  <div
    class="inline-flex rounded-lg border border-slate-300 bg-slate-100 p-0.5"
    role="group"
    aria-label="Display mode"
  >
    <button
      v-for="mode in MODES"
      :key="mode.label"
      type="button"
      class="inline-flex items-center gap-1.5 rounded-md px-3 py-1.5 text-sm font-semibold transition"
      :class="editMode === mode.value
        ? 'bg-white text-brand-600 shadow-sm'
        : 'text-slate-500 hover:text-slate-700'"
      :aria-pressed="editMode === mode.value"
      @click="ui.setEditMode(mode.value)"
    >
      <i :class="mode.icon" aria-hidden="true" />
      {{ mode.label }}
    </button>
  </div>
</template>
