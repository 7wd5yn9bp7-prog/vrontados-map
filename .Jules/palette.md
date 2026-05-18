## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-05-18 - Global Button Accessibility
**Learning:** By default, native `button` elements lack global keyboard focus indicators in some custom designs.
**Action:** When working on UX and accessibility, ensure all interactive buttons have a clear, consistent focus state using `button:focus-visible` with an appropriate `box-shadow` or `outline` to support keyboard navigation.
