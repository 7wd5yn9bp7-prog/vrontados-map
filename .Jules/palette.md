## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-11-20 - Global Focus Visible Styles
**Learning:** The application lacks global `:focus-visible` styles for interactive elements, which is a major keyboard accessibility issue.
**Action:** Add a global `:focus-visible` style rule for `button` and `a` elements using `outline` and `outline-offset` to provide clear focus rings without interfering with existing `box-shadow` styles.
