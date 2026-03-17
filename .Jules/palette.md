## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Skip Links and Dynamic Contextual Labels
**Learning:** Single-page applications with complex structural containers (like maps) can trap keyboard focus or make it tedious for keyboard users to navigate past them. Also, interactive buttons nested in dynamically generated DOM items (like maps markers or list cards) need descriptive ARIA labels to be distinguishable by screen readers.
**Action:** Always provide skip links (e.g., `#mapContainer` with `tabindex="-1"`) to allow bypassing large sections. Always ensure action buttons (e.g., "Street View") dynamically inject contextual entity names (e.g., `aria-label="Street View για ${safeName}"`).
