## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-24 - Nested Interactive Elements Anti-Pattern
**Learning:** The `.place-card` elements contained inner `<button>` elements while simultaneously having `role="button"` and `tabindex="0"` applied to the container. This nested interactive element anti-pattern violates ARIA rules and hides inner content from screen readers.
**Action:** Removed container-level interactive attributes and replaced them with a semantic inner button (`.map-view-btn`). Used the `:focus-within` CSS pseudo-class on the container to maintain visual focus state for keyboard navigation.
