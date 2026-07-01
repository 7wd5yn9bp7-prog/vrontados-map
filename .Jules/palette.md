## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-07-01 - Global Focus Visible Styles
**Learning:** Adding a global `*:focus-visible` style improves keyboard accessibility across the entire app by ensuring all interactive elements have a clear focus indicator.
**Action:** When adding global focus styles, explicitly use `outline: none !important;` on elements that already implement custom focus indicators (e.g., via `box-shadow`) to prevent the global outline from overriding the custom visual state.
