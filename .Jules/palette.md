## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-06-08 - Global Focus Indicators
**Learning:** Adding global `:focus-visible` styles with `outline` is crucial for keyboard navigation. However, existing components with custom structural focus indicators (like `box-shadow`) may require `outline: none !important;` to avoid visual conflicts.
**Action:** Always test global focus additions to ensure they don't override or conflict with custom component-level focus states.
