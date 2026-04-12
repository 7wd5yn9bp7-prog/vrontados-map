## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-11-20 - Nested Interactive Element Anti-Pattern
**Learning:** Applying `role="button"` and `tabindex` to a container (`.place-card`) that already contains interactive elements (like a "Street View" `<button>`) creates a nested interactive element anti-pattern. This violates ARIA rules, hiding inner semantic buttons from screen readers.
**Action:** Rely on inner semantic `<button>` elements for interactivity. Use the `:focus-within` CSS pseudo-class on the container to provide visual feedback for keyboard users navigating through the inner buttons.
