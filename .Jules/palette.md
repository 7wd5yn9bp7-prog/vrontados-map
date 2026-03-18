## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Skip Link Focus
**Learning:** When configuring structural container elements (like `#mapContainer`) with `tabindex="-1"` so they can receive programmatic focus from a skip link, apply `outline: none;` on the `:focus-visible` state to prevent an unwanted visual focus ring.
**Action:** Always add `#container:focus-visible { outline: none; }` when adding a skip link that targets a non-interactive container.
