## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-06-15 - Focus State Enhancements
**Learning:** Adding global `*:focus-visible` outlines significantly improves keyboard accessibility across standard interactive elements (buttons, links). However, custom interactive elements (like `.place-card` and `.gallery-card`) that already utilize custom indicators (e.g. `box-shadow`) to signal focus need `outline: none !important;` to prevent visual collision.
**Action:** When creating global focus indicators, systematically review elements with pre-existing custom focus treatments and override the global outline with `!important` to maintain visual coherence.
