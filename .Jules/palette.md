## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-05-17 - Button Keyboard Focus Accessibility
**Learning:** Native `button` elements in this application's custom CSS theme were found to lack a visual focus state upon keyboard navigation, breaking keyboard accessibility (WCAG 2.4.7 Focus Visible). Relying on default browser outlines is insufficient when custom styles (like `outline: none;`) override them without a fallback.
**Action:** Always ensure a global `button:focus-visible` rule is implemented. Use `box-shadow` instead of `outline` when following the application's existing design system for custom elements to provide clear, consistent visual feedback for keyboard users.
