## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-04 - Add focus-visible states to custom interactive elements
**Learning:** When resetting button styles (e.g., removing outlines and adding custom backgrounds), interactive elements lose their default keyboard focus indicators.
**Action:** Always add a global `button:focus-visible` or element-specific `:focus-visible` outline using `outline: 2px solid var(--primary); outline-offset: 2px;` to ensure clear keyboard navigability without affecting mouse users.
