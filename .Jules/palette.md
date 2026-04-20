## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-10-24 - Missing Keyboard Focus Indicators on Custom Buttons
**Learning:** Custom buttons designed with CSS backgrounds and borders often lose their default browser focus outline, making them inaccessible to keyboard users unless explicitly re-styled.
**Action:** Always add a consistent `:focus-visible` state using a `box-shadow` pattern (e.g., `0 0 0 3px rgba(...)`) and `outline: none` to maintain accessibility without compromising visual design.
