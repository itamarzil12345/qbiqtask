/** Admin filter-visibility settings API. */
import type { FilterSettings } from "@/types";
import { request } from "./client";

export function fetchFilterSettings(): Promise<FilterSettings> {
  return request<FilterSettings>("/settings/filters");
}

export function saveFilterSettings(settings: FilterSettings): Promise<FilterSettings> {
  return request<FilterSettings>("/settings/filters", {
    method: "PUT",
    body: JSON.stringify(settings),
  });
}
