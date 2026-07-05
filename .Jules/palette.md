## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-07-05 - Add global keyboard focus-visible styles
**Learning:** In a custom UI with complex focus states (like custom outlines or shadows on active cards), it's important to provide a default `:focus-visible` fallback for elements that might lack one, while ensuring components with custom focus indicators use `outline: none !important;` to avoid conflicting global styles.
**Action:** When adding global accessibility styles, specifically test interactive components that already had custom visual states to ensure they don't break or visually clash.
