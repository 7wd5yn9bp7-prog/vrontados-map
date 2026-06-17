## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-17 - Adding Global Focus Visible Styles
**Learning:** When implementing global `:focus-visible` styles using `outline`, elements with custom focus indicators (e.g., using `box-shadow`) may require `outline: none !important;` to ensure the global outline does not conflict with or override the custom indicator.
**Action:** Always verify if custom interactive elements like cards have their own focus states using `box-shadow` or borders, and apply `outline: none !important;` to prevent double-focus rings.
