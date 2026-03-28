## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Sidebar Cards Keyboard Accessibility
**Learning:** Relying on global container click listeners with `role="button"` and nested interactive elements breaks screen reader navigation and keyboard logic.
**Action:** Add explicit internal semantic buttons (like the `map-view-btn` for "Προβολή") inside the container's `.card-actions` section and rely on `:focus-within` for the container's visual active state.
