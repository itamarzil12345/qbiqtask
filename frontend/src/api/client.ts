/** Thin fetch wrapper: timeout, retries, and typed error handling. */
import { API_BASE_URL, API_RETRY_COUNT, REQUEST_TIMEOUT_MS } from "@/constants";

export class ApiError extends Error {
  constructor(
    message: string,
    public readonly status?: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function fetchWithTimeout(url: string, init?: RequestInit): Promise<Response> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);
  try {
    return await fetch(url, { ...init, signal: controller.signal });
  } finally {
    clearTimeout(timer);
  }
}

async function parseError(res: Response): Promise<never> {
  let detail = res.statusText;
  try {
    const body = await res.json();
    detail = body.detail ?? detail;
  } catch {
    /* non-JSON error body — keep the status text */
  }
  throw new ApiError(detail, res.status);
}

/** Perform a request with automatic retry on transient network failures. */
export async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let lastError: unknown;
  for (let attempt = 0; attempt <= API_RETRY_COUNT; attempt++) {
    try {
      const res = await fetchWithTimeout(`${API_BASE_URL}${path}`, {
        headers: { "Content-Type": "application/json" },
        ...init,
      });
      if (!res.ok) {
        // 4xx are deterministic — do not retry them.
        if (res.status < 500) return parseError(res);
        throw new ApiError(res.statusText, res.status);
      }
      return (await res.json()) as T;
    } catch (err) {
      lastError = err;
      if (err instanceof ApiError && err.status && err.status < 500) throw err;
    }
  }
  throw lastError instanceof ApiError
    ? lastError
    : new ApiError("Network request failed. Please check your connection.");
}
