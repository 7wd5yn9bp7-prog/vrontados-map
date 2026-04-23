## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Focus Visible Pattern
**Learning:** The design system uses a specific box-shadow pattern for keyboard focus rather than native browser outlines to maintain visual consistency.
**Action:** Use `box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4)` and `outline: none` for `:focus-visible` states on all interactive elements.
