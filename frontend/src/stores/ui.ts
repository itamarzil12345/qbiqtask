/** Global UI state: view vs. edit (admin) mode, persisted to localStorage. */
import { defineStore } from "pinia";
import { ref, watch } from "vue";
import { EDIT_MODE_STORAGE_KEY } from "@/constants";

export const useUiStore = defineStore("ui", () => {
  const editMode = ref(localStorage.getItem(EDIT_MODE_STORAGE_KEY) === "true");

  function setEditMode(value: boolean): void {
    editMode.value = value;
  }

  watch(editMode, (value) =>
    localStorage.setItem(EDIT_MODE_STORAGE_KEY, String(value)),
  );

  return { editMode, setEditMode };
});
