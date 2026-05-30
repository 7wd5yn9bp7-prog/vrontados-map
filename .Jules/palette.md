## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-05-30 - Global Focus Visible Styling
**Learning:** Relying on default browser focus states in custom dark themes leads to poor keyboard accessibility due to low contrast and inconsistency.
**Action:** Implement explicit global `:focus-visible` styles with custom `outline` and `outline-offset` to ensure clear, brand-aligned keyboard navigation indicators across all interactive elements.
