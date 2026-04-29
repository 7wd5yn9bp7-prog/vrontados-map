## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-04-29 - Global Keyboard Focus Styles
**Learning:** Adding global CSS pseudo-class rules like `button:focus-visible` can inadvertently override specific class-based styles (like `border-radius`) due to higher specificity. Native outlines often break visual consistency.
**Action:** Use the established `box-shadow` pattern (`box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.4)`) with `outline: none` for keyboard focus indicators, and avoid including shape/layout properties in global focus rules to prevent unintended visual regressions.
