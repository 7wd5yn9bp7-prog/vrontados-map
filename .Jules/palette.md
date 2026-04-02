## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-24 - Nested Interactive Elements Anti-pattern
**Learning:** Making entire container elements (like `.place-card`) focusable with `role="button"` and `tabindex="0"` while they contain inner interactive elements (like buttons) creates a nested interactive element anti-pattern that violates ARIA rules and breaks screen readers.
**Action:** Rely on inner semantic buttons for accessibility and use the `:focus-within` CSS pseudo-class on the container to provide visual feedback for keyboard users. Ensure inner buttons call `event.stopPropagation()` to prevent double-triggering parent click handlers.
