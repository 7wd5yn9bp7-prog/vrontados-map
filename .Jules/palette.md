## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-04-08 - Fixing Nested Interactive Elements Anti-pattern
**Learning:** Applying `role="button"` and `tabindex` to generic container elements (like `.place-card`) that already contain inner interactive elements (like the "Street View" button) creates an accessibility anti-pattern. Screen readers struggle with nested interactive elements.
**Action:** Removed container-level interactive ARIA attributes. Added a semantic inner `<button>` for the primary action ("Στον Χάρτη"), and replaced the container's `:focus-visible` CSS with `:focus-within` to maintain keyboard focus styling without breaking ARIA rules.
