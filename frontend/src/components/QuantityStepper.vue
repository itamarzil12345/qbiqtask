<script setup lang="ts">
const props = defineProps<{ quantity: number; min?: number }>();
const emit = defineEmits<{ update: [value: number] }>();

function change(delta: number): void {
  const next = props.quantity + delta;
  if (next < (props.min ?? 1)) return;
  emit("update", next);
}
</script>

<template>
  <div class="inline-flex items-center rounded-lg border border-slate-300">
    <button
      type="button"
      class="px-3 py-1 text-lg text-slate-600 hover:bg-slate-100 disabled:opacity-40"
      :disabled="quantity <= (min ?? 1)"
      aria-label="Decrease quantity"
      @click="change(-1)"
    >
      −
    </button>
    <span class="w-10 text-center font-medium" aria-live="polite">{{ quantity }}</span>
    <button
      type="button"
      class="px-3 py-1 text-lg text-slate-600 hover:bg-slate-100"
      aria-label="Increase quantity"
      @click="change(1)"
    >
      +
    </button>
  </div>
</template>
