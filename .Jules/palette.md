## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-20 - Keyboard Focus Indicators
**Learning:** Custom interactive elements (like icon buttons and map controls) often lose default browser focus rings when styled. Relying solely on hover states creates a severe accessibility barrier for keyboard navigation.
**Action:** Always implement explicit `:focus-visible` styles with sufficient contrast (e.g., `outline: 2px solid var(--text-primary); outline-offset: 2px;`) for all custom buttons and interactive elements, ensuring keyboard users have clear visual feedback without affecting mouse users.
