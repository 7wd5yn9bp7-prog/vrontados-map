## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-11-20 - Global Button Focus Accessibility
**Learning:** Native `button` elements across the application often lack visually distinct keyboard focus indicators, relying only on default browser outlines or hover states which are inaccessible to keyboard users.
**Action:** Always add a global `button:focus-visible` rule (using an app-consistent `box-shadow`) to ensure accessible, consistent keyboard navigation without visually disrupting mouse interactions.
