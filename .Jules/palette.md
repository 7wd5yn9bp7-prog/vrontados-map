## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-04-26 - Consistent Keyboard Focus Indicators
**Learning:** When adding global CSS pseudo-class rules (like `button:focus-visible`) to an existing stylesheet, avoid including shape or layout properties such as `border-radius: inherit`. These can inadvertently override specific class-based styles due to the higher specificity of the pseudo-class selector.
**Action:** Use the established `box-shadow` pattern (e.g., `box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4)`) with `outline: none` instead of native outlines to maintain visual consistency while ensuring accessibility, without altering layout properties.
