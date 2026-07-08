/** Reusable async-state helper: tracks loading, error and data for a fetch. */
import { ref, shallowRef } from "vue";
import { ApiError } from "@/api/client";

export function useAsyncData<T>(loader: () => Promise<T>) {
  const data = shallowRef<T | null>(null);
  const error = ref<string | null>(null);
  const loading = ref(false);

  async function run(): Promise<void> {
    loading.value = true;
    error.value = null;
    try {
      data.value = await loader();
    } catch (err) {
      error.value =
        err instanceof ApiError ? err.message : "Something went wrong. Please try again.";
    } finally {
      loading.value = false;
    }
  }

  return { data, error, loading, run };
}
