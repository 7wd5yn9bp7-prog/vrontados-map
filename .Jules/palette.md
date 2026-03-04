## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Skip Links and Structural Focus
**Learning:** When using skip links to bypass navigation sidebars, the target container (like `#mapContainer`) requires `tabindex="-1"` to be focusable programmatically. However, this causes standard browsers to display a focus ring on the entire structural layout block.
**Action:** When adding skip links, always apply `outline: none;` on the `:focus-visible` pseudo-class of the target structural container to maintain a clean UI while preserving programmatic focus for screen readers and keyboard navigation.
