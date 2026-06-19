## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-19 - Add global focus-visible styles for keyboard accessibility
**Learning:** In projects heavily utilizing custom interactive elements (buttons, toggles, cards), relying on native browser focus outlines often results in inconsistent or missing focus states, especially when custom styles (like `background: none` or `border`) override default behaviors. Keyboard users need clear, consistent visual indicators.
**Action:** Always ensure a global `:focus-visible` utility or apply comprehensive focus states to all interactive elements (`button`, `[role="button"]`, `a`) to guarantee visibility without disrupting mouse user experience.
