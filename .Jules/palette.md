## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Skip Link Focus Management
**Learning:** Structural container elements targeted by skip-to-content links require `tabindex="-1"` to receive programmatic focus. However, this causes them to display an unwanted visual focus ring when the skip link is clicked.
**Action:** When configuring structural container elements with `tabindex="-1"` so they can receive programmatic focus from a skip link, apply `outline: none;` on the `:focus-visible` state to prevent an unwanted visual focus ring.
