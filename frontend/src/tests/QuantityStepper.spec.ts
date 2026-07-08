import { describe, expect, it } from "vitest";
import { mount } from "@vue/test-utils";
import QuantityStepper from "@/components/QuantityStepper.vue";

const DECREASE = '[aria-label="Decrease quantity"]';
const INCREASE = '[aria-label="Increase quantity"]';

describe("QuantityStepper (component behavior)", () => {
  it("renders the current quantity", () => {
    const wrapper = mount(QuantityStepper, { props: { quantity: 3 } });
    expect(wrapper.text()).toContain("3");
  });

  it("emits an increased value when + is clicked", async () => {
    const wrapper = mount(QuantityStepper, { props: { quantity: 2 } });
    await wrapper.get(INCREASE).trigger("click");
    expect(wrapper.emitted("update")?.[0]).toEqual([3]);
  });

  it("emits a decreased value when − is clicked", async () => {
    const wrapper = mount(QuantityStepper, { props: { quantity: 2 } });
    await wrapper.get(DECREASE).trigger("click");
    expect(wrapper.emitted("update")?.[0]).toEqual([1]);
  });

  it("disables decrement at the minimum and does not emit", async () => {
    const wrapper = mount(QuantityStepper, { props: { quantity: 1 } });
    const decrease = wrapper.get(DECREASE);
    expect((decrease.element as HTMLButtonElement).disabled).toBe(true);
    await decrease.trigger("click");
    expect(wrapper.emitted("update")).toBeUndefined();
  });

  it("uses native, labelled buttons (accessible & keyboard-operable)", () => {
    const wrapper = mount(QuantityStepper, { props: { quantity: 2 } });
    const buttons = wrapper.findAll("button");
    expect(buttons).toHaveLength(2);
    // Native <button> elements are focusable and Enter/Space-activatable,
    // and each exposes an accessible name via aria-label.
    for (const button of buttons) {
      expect(button.attributes("aria-label")).toBeTruthy();
    }
  });
});
