## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-05-10 - Global Button Focus Styles
**Learning:** When adding global CSS pseudo-class rules (like `button:focus-visible`) to an existing stylesheet, avoid including shape or layout properties such as `border-radius: inherit`. These can inadvertently override specific class-based styles due to the higher specificity of the pseudo-class selector (e.g., `0,1,1`), causing unintended visual regressions.
**Action:** Implement `button:focus-visible` globally using `outline: none;` and `box-shadow` without border-radius constraints to ensure keyboard accessibility across all buttons.
