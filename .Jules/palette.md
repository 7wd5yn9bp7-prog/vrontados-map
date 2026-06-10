## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.


## 2026-06-10 - Global Focus-Visible Styles
**Learning:** Global `:focus-visible` styles are crucial to ensure all interactive elements without custom focus indicators are keyboard accessible.
**Action:** Implement `*:focus-visible` with `outline` and `outline-offset` to provide baseline accessibility, while using `outline: none !important;` on elements that already implement bespoke structural focus indicators (like `box-shadow`).
