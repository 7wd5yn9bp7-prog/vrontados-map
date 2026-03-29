## 2024-10-25 - Nested Interactive Elements Anti-Pattern
**Learning:** Adding `role="button"` and `tabindex="0"` to container elements (like `.place-card`) that already contain inner interactive elements (like buttons) creates an accessibility anti-pattern, violating ARIA rules and hiding inner content from screen readers.
**Action:** Remove container-level interactive attributes. Rely on inner semantic buttons for accessibility and use `:focus-within` on the container to provide visual feedback for keyboard users.

## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
