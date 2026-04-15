## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2025-04-15 - Focus Visibility Accessibility
**Learning:** The application's custom CSS resets and styles omit default `:focus-visible` outlines for interactive buttons (`.map-btn`, `.street-view-btn`, etc.), breaking keyboard navigation visibility.
**Action:** When working on custom CSS without a framework, explicitly add a global `button:focus-visible` rule (e.g., using `outline: 2px solid var(--primary); outline-offset: 2px;`) to guarantee keyboard users can perceive focus.
