## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-07 - Global Focus-Visible Styles
**Learning:** When implementing global `:focus-visible` styles using `outline`, components with custom focus indicators (like `box-shadow` on `.place-card`) may require `outline: none !important;` to prevent conflicting focus rings.
**Action:** Always verify keyboard navigation after adding global focus styles to ensure custom component focus indicators aren't overridden or visually messy.
