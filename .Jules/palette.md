## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-05-02 - Button Focus Accessibility
**Learning:** Buttons across the application lack consistent keyboard focus styles, which harms accessibility.
**Action:** Always include a global `button:focus-visible` rule (using `outline: none` and `box-shadow`) to ensure all interactive buttons are clearly highlighted during keyboard navigation.
