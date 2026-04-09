## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2025-02-14 - Implementing Faux Block Link Pattern for Cards
**Learning:** Making an entire card clickable using `role="button"` while it contains inner interactive elements (like a "Street View" button) causes accessibility and usability regressions (nested interactive elements). Screen readers struggle to parse it, and users cannot easily understand the structure. Removing the role altogether but leaving a click listener creates an un-announced interactive element.
**Action:** Use the "Faux Block Link" (or button) pattern. Place a native `<button>` or `<a>` as the main heading element of the card. Apply `::after { content: ''; position: absolute; inset: 0; }` to stretch its click target over the entire relative card container. Ensure any secondary inner buttons have a relative `z-index` so they stay clickable on top of the stretched link. This gives native semantics to the card while preserving inner interactions cleanly.
