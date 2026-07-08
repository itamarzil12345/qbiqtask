<script setup lang="ts">
defineProps<{ message: string }>();
defineEmits<{ retry: [] }>();
</script>

<template>
  <div
    role="alert"
    class="flex flex-col items-center gap-3 rounded-xl border border-red-200
      bg-red-50 p-8 text-center"
  >
    <i class="pi pi-exclamation-triangle text-3xl text-red-500" aria-hidden="true" />
    <p class="font-medium text-red-700">{{ message }}</p>
    <button type="button" class="btn-primary" @click="$emit('retry')">
      <i class="pi pi-refresh" aria-hidden="true" />
      Try again
    </button>
  </div>
</template>
