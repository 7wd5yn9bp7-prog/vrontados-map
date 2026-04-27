## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-04-27 - Global Focus Styles
**Learning:** Adding global pseudo-class rules like `button:focus-visible` with inherited shape/layout properties (e.g., `border-radius: inherit`) can inadvertently override specific class-based styles due to higher specificity, causing visual regressions.
**Action:** When implementing global focus indicators, only apply necessary accessibility properties (like `outline: none` and `box-shadow`) and strictly avoid layout or shape properties.
