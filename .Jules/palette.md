## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-06-13 - Global Focus Styles
**Learning:** Adding global `*:focus-visible` styles improves keyboard navigation accessibility across all interactive elements (like tabs and map buttons). However, elements with custom focus indicators (like `.place-card` using `box-shadow`) require `outline: none !important;` to ensure the global outline does not visually conflict with the custom indicator.
**Action:** When implementing global `:focus-visible` styles using `outline`, always review existing custom focus states and apply `!important` overrides where necessary to preserve intended visual designs.
