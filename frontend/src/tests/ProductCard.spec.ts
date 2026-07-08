import { describe, expect, it } from "vitest";
import { mount, RouterLinkStub } from "@vue/test-utils";
import ProductCard from "@/components/ProductCard.vue";
import { ROUTE_NAMES } from "@/constants";
import type { ProductSummary } from "@/types";

const PRODUCT: ProductSummary = {
  id: "vue-course",
  name: "Vue 3 Mastery Course",
  price: 89,
  category: "Courses",
  shortDescription: "Build production apps with Vue 3.",
  thumbnailUrl: "https://example.com/vue.png",
};

function render() {
  return mount(ProductCard, {
    props: { product: PRODUCT },
    global: { stubs: { RouterLink: RouterLinkStub } },
  });
}

describe("ProductCard (component behavior)", () => {
  it("renders the product name, category and formatted price", () => {
    const wrapper = render();
    expect(wrapper.text()).toContain("Vue 3 Mastery Course");
    expect(wrapper.text()).toContain("Courses");
    expect(wrapper.text()).toContain("$89.00");
  });

  it("links to the product details route by id", () => {
    const link = render().getComponent(RouterLinkStub);
    expect(link.props("to")).toEqual({
      name: ROUTE_NAMES.productDetails,
      params: { id: PRODUCT.id },
    });
  });

  it("gives the thumbnail descriptive alt text (a11y)", () => {
    const img = render().get("img");
    expect(img.attributes("alt")).toBe(PRODUCT.name);
  });
});
