## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-24 - Nested Interactive Elements in Cards
**Learning:** Adding `role="button"` and `tabindex="0"` directly to container elements (`.place-card`) that contain inner interactive elements (like the Street View button) creates an ARIA nesting anti-pattern, hiding inner content from screen readers.
**Action:** Remove button semantics from the container. Instead, provide inner semantic `<button>` elements for the primary actions, and use CSS `:focus-within` on the container for visual feedback.
