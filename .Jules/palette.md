## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-03-14 - Skip Links targeting Container Elements
**Learning:** When adding 'Skip to Content/Map' links for accessibility that target structural containers (like `<main>` or `<div id="mapContainer">`), the target element must have `tabindex="-1"` to receive programmatic focus. However, this causes standard browsers to draw an unwanted visual focus ring around the entire container.
**Action:** Always combine `tabindex="-1"` on structural container targets with a specific CSS rule `#targetElement:focus-visible { outline: none; }` to maintain keyboard focus without degrading visual UX.
