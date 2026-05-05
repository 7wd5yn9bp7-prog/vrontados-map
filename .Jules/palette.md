## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-05-18 - Global Button Focus Visibility
**Learning:** Adding a global `button:focus-visible` rule is necessary when using custom styled buttons, since native focus outlines might be hidden, overridden, or visually inconsistent with the rest of the application's glassmorphism style. Custom shadows for focus states work better for modern UI.
**Action:** Always verify keyboard accessibility on custom buttons and add an explicit `button:focus-visible` CSS rule (like `box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4); outline: none;`) to ensure screen reader users and keyboard navigators can see which element has focus.
