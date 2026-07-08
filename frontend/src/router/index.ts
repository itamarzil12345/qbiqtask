/** Vue Router configuration with lazy-loaded views and a 404 catch-all. */
import { createRouter, createWebHistory } from "vue-router";
import { ROUTE_NAMES } from "@/constants";

const router = createRouter({
  history: createWebHistory(),
  scrollBehavior: () => ({ top: 0 }),
  routes: [
    {
      path: "/",
      name: ROUTE_NAMES.products,
      component: () => import("@/views/ProductListView.vue"),
    },
    {
      path: "/products/:id",
      name: ROUTE_NAMES.productDetails,
      component: () => import("@/views/ProductDetailsView.vue"),
      props: true,
    },
    {
      path: "/cart",
      name: ROUTE_NAMES.cart,
      component: () => import("@/views/CartView.vue"),
    },
    {
      path: "/:pathMatch(.*)*",
      name: ROUTE_NAMES.notFound,
      component: () => import("@/views/NotFoundView.vue"),
    },
  ],
});

export default router;
