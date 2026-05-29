## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-05-29 - Global Focus Styles with Outline
**Learning:** When implementing global `:focus-visible` styles for interactive elements that might already use `box-shadow` for structural design (like elevated buttons), using `box-shadow` for focus rings can inadvertently overwrite and destroy the element's baseline shadow.
**Action:** Prefer using `outline` and `outline-offset` to provide focus rings, as they do not conflict with existing `box-shadow`s.
