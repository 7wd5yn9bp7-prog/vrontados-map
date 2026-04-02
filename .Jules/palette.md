## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-11-20 - Fix Nested Interactive Elements Anti-Pattern
**Learning:** When making generic container elements (like `.place-card`) clickable, do not apply `role="button"` or `tabindex="0"` to the container if it contains inner interactive elements (like a Street View button). This creates a nested interactive element anti-pattern that violates ARIA rules and hides inner content from screen readers.
**Action:** Rely on inner semantic buttons for interaction and accessibility, and use the `:focus-within` CSS pseudo-class on the container to provide visual feedback for keyboard users.
