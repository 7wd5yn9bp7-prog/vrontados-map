## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-05-24 - Unifying Native Button Focus States
**Learning:** Native `<button>` elements across the application were relying on default browser outlines, lacking the custom accessibility styling applied to custom interactive `div` cards (`role="button"`).
**Action:** Always apply the shared design system's `:focus-visible` `box-shadow` (e.g., `0 0 0 3px rgba(...)`) globally to `button:focus-visible` with `outline: none` to unify keyboard navigation accessibility.
