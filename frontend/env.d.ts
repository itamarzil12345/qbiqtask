/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Backend API host (no scheme), injected at build time in production. */
  readonly VITE_API_ORIGIN?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}

declare module "*.vue" {
  import type { DefineComponent } from "vue";
  const component: DefineComponent<{}, {}, any>;
  export default component;
}
