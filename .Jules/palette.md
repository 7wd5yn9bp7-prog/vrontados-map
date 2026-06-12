## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## $(date +%Y-%m-%d) - Interactive Map Focus Styles
**Learning:** Elements with custom hover and focus indicators (like box-shadow or border changes) often need `outline: none !important;` alongside their custom `:focus-visible` styles when a global `:focus-visible` outline is introduced, otherwise both the global outline and the custom shadow/border will overlap.
**Action:** When implementing global focus styles for a design system, always verify components with existing custom focus/hover behaviors to ensure they gracefully override the global outline with their own branded `:focus-visible` indicators.
