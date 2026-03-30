## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Nested Interactive Elements Anti-Pattern
**Learning:** Applying `role="button"` and `tabindex="0"` to a container `div` that already contains interactive elements (like secondary buttons or links) creates a nested interactive element anti-pattern. This hides inner content from screen readers and violates ARIA rules.
**Action:** Remove container-level ARIA attributes and rely on inner semantic buttons for interaction. Use the `:focus-within` CSS pseudo-class on the container to maintain visual focus feedback for keyboard users without compromising accessibility.
