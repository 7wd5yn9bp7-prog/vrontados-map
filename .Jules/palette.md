## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-05-23 - Avoid nested interactive elements in generic containers
**Learning:** Making generic container elements (like `.gallery-card` or `.place-card`) clickable by applying `role="button"` and `tabindex="0"` creates an accessibility anti-pattern if the container also contains inner interactive elements (like buttons or links). This violates ARIA rules and hides inner content from screen readers.
**Action:** Rely on the inner semantic buttons for accessibility and interactivity. Use the `:focus-within` CSS pseudo-class on the container to provide visual feedback for keyboard users without nesting interactive elements.
