## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-06-24 - Global Focus Styles Conflict
**Learning:** Implementing global `:focus-visible` styles with `outline` can unintentionally override elements with their own custom focus indicators (e.g., using `box-shadow`).
**Action:** When adding global focus styles, ensure elements with custom focus states use `outline: none !important;` to prevent visual conflicts.
