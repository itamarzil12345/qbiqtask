<script setup lang="ts">
import { reactive, ref } from "vue";
import { deleteProduct, updateProduct } from "@/api/products";
import { ApiError } from "@/api/client";
import type { Product, ProductUpdate } from "@/types";

const props = defineProps<{ product: Product }>();
const emit = defineEmits<{ saved: [product: Product]; deleted: [product: Product] }>();

const form = reactive<ProductUpdate>({
  name: props.product.name,
  price: props.product.price,
  category: props.product.category,
  shortDescription: props.product.shortDescription,
  longDescription: props.product.longDescription,
  thumbnailUrl: props.product.thumbnailUrl,
});

const TEXT_FIELDS: { key: keyof ProductUpdate; label: string }[] = [
  { key: "name", label: "Name" },
  { key: "category", label: "Category" },
  { key: "thumbnailUrl", label: "Thumbnail URL" },
  { key: "shortDescription", label: "Short description" },
];

const saving = ref(false);
const deleting = ref(false);
const saved = ref(false);
const error = ref<string | null>(null);
const inputClass =
  "mt-1 h-10 w-full rounded-lg border border-slate-300 px-3 text-sm text-slate-900 " +
  "focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20";

function onInput(key: keyof ProductUpdate, event: Event): void {
  (form[key] as string) = (event.target as HTMLInputElement).value;
}

async function save(): Promise<void> {
  saving.value = true;
  error.value = null;
  try {
    const updated = await updateProduct(props.product.id, { ...form });
    emit("saved", updated);
    saved.value = true;
    setTimeout(() => (saved.value = false), 1500);
  } catch (err) {
    error.value = err instanceof ApiError ? err.message : "Save failed. Try again.";
  } finally {
    saving.value = false;
  }
}

async function remove(): Promise<void> {
  const confirmed = window.confirm(`Delete ${props.product.name} from the shop?`);
  if (!confirmed) return;

  deleting.value = true;
  error.value = null;
  try {
    const deleted = await deleteProduct(props.product.id);
    emit("deleted", deleted);
  } catch (err) {
    error.value = err instanceof ApiError ? err.message : "Delete failed. Try again.";
  } finally {
    deleting.value = false;
  }
}
</script>

<template>
  <form
    class="space-y-4 rounded-lg border border-amber-300 bg-amber-50 p-5 shadow-sm shadow-amber-200/50"
    @submit.prevent="save"
  >
    <div class="flex items-center gap-2 text-amber-800">
      <i class="pi pi-pencil" aria-hidden="true" />
      <h2 class="text-sm font-bold uppercase">Edit mode · product details</h2>
    </div>

    <label v-for="field in TEXT_FIELDS" :key="field.key" class="block text-sm font-medium text-slate-700">
      {{ field.label }}
      <input
        :value="form[field.key]"
        type="text"
        :class="inputClass"
        required
        @input="onInput(field.key, $event)"
      />
    </label>

    <label class="block text-sm font-medium text-slate-700">
      Price (USD)
      <input v-model.number="form.price" type="number" min="0" step="0.01" :class="inputClass" required />
    </label>

    <label class="block text-sm font-medium text-slate-700">
      Long description
      <textarea
        v-model="form.longDescription"
        rows="4"
        class="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm text-slate-900
          focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20"
      />
    </label>

    <div class="flex items-center gap-3">
      <button type="submit" class="btn-primary" :disabled="saving || deleting">
        <i v-if="saving" class="pi pi-spin pi-spinner" aria-hidden="true" />
        {{ saved ? "Saved ✓" : "Save changes" }}
      </button>
      <span v-if="error" role="alert" class="text-sm text-red-600">{{ error }}</span>
    </div>

    <div class="border-t border-amber-200 pt-4">
      <button
        type="button"
        class="inline-flex items-center justify-center gap-2 rounded-lg border border-red-200 bg-white
          px-4 py-2 font-medium text-red-700 transition hover:bg-red-50
          disabled:cursor-not-allowed disabled:opacity-50"
        :disabled="saving || deleting"
        @click="remove"
      >
        <i :class="deleting ? 'pi pi-spin pi-spinner' : 'pi pi-trash'" aria-hidden="true" />
        {{ deleting ? "Deleting..." : "Delete product" }}
      </button>
    </div>
  </form>
</template>
