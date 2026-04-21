## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-04-21 - Global Keyboard Focus Indicators
**Learning:** When adding global CSS pseudo-class rules like `button:focus-visible` to an existing stylesheet, using the established `box-shadow` pattern with `outline: none` improves keyboard accessibility while maintaining visual consistency. Avoiding shape/layout properties like `border-radius: inherit` in global pseudo-classes prevents inadvertently overriding specific class-based styles due to specificity differences.
**Action:** Always use a consistent `box-shadow` pattern without layout properties for global focus states to ensure accessibility without causing visual regressions.
