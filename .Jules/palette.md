## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-04-17 - Button Keyboard Accessibility
**Learning:** Semantic HTML buttons across the application lack consistent, highly visible keyboard focus states, hindering accessibility for keyboard navigation users.
**Action:** Implement global `button:focus-visible` styles to ensure all interactive elements receive adequate visual indication when focused via keyboard.
