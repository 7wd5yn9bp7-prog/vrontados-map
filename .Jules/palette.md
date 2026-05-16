## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-05-16 - Button Focus Styles
**Learning:** Native `button` elements (e.g. `map-btn`, `sidebar-toggle`) lack consistent keyboard focus indicators, degrading keyboard accessibility.
**Action:** Always add a distinct `:focus-visible` style (e.g., using a standardized `box-shadow`) to button elements globally or on base classes to ensure consistent keyboard navigation support.
