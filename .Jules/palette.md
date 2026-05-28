## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-05-28 - Interactive Map Focus States
**Learning:** Custom UI components like map control overlays and custom tabs frequently lack robust browser focus-visible states compared to native HTML controls.
**Action:** Always implement a global `button:focus-visible` override utilizing CSS variables for theme consistency when relying heavily on styled interactive div/button overlays.
