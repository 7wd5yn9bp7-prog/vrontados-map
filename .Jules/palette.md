## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-06-30 - Gallery Card Accessibility
**Learning:** Found that secondary card elements (like `.gallery-card`) dynamically rendered without native button semantics were missing keyboard accessibility, similar to earlier findings with `.place-card`.
**Action:** Always verify all dynamically rendered interactive card elements for proper `role="button"`, `tabindex="0"`, `aria-label`, and explicit keyboard event listeners (Enter/Space) to ensure consistent accessibility across all views.
