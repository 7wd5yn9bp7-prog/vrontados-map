## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-05-04 - Button Keyboard Accessibility
**Learning:** Buttons in the application lack a consistent, visually integrated focus state for keyboard navigation.
**Action:** Use the established `box-shadow` pattern (e.g., `box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4)`) with `outline: none` for `button:focus-visible` to maintain visual consistency while ensuring accessibility. Avoid including shape or layout properties in global pseudo-class rules to prevent overriding specific component styles.
