## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Nested Interactive Elements Anti-pattern
**Learning:** Adding `role="button"` and `aria-label` to container elements (like `.place-card`) that contain inner interactive elements (like `.street-view-btn`) creates a nested interactive element anti-pattern. This violates ARIA rules, hides inner content from screen readers, and creates confusing keyboard navigation.
**Action:** Instead of applying ARIA roles to the container, rely on the inner semantic buttons (e.g., `<button>`) for accessibility. Use the `:focus-within` CSS pseudo-class on the container to provide visual feedback for keyboard users, and let events bubble up from inner non-interactive areas.
