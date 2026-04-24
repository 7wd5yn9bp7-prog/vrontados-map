## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-04-24 - Focus states on buttons
**Learning:** Native button outlines are disabled or inconsistent across the application without focus-visible styles.
**Action:** When adding global CSS pseudo-class rules (like `button:focus-visible`) to an existing stylesheet, avoid including shape or layout properties such as `border-radius: inherit` which can inadvertently override specific class-based styles. Instead, use `box-shadow` with `outline: none`.
