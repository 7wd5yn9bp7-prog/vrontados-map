## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Global Focus Indicators
**Learning:** Adding global `button:focus-visible` without `border-radius` ensures custom buttons with varying corner radii receive consistent accessibility focus rings. The `box-shadow` automatically follows the element's existing `border-radius` without needing to declare it, preventing unintended shape overrides caused by CSS specificity conflicts.
**Action:** Always apply `outline: none; box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4);` globally to interactive elements, relying on their individual `border-radius` to clip the shadow correctly.
