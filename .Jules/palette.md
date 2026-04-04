## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Nested Interactive Element Anti-Pattern
**Learning:** Adding `role="button"` and `tabindex` to generic container elements (like `.place-card`) that contain inner interactive elements (like buttons) creates an anti-pattern that violates ARIA rules and hides inner content from screen readers.
**Action:** Remove `role="button"` and `tabindex` from the container. Instead, rely on inner semantic buttons for accessibility and use the `:focus-within` CSS pseudo-class on the container to provide visual feedback for keyboard users.
