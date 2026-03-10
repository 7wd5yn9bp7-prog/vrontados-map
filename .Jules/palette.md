## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Dynamic Strings in HTML Attributes
**Learning:** When injecting dynamic strings (like place names) into HTML attributes such as `aria-label` using template literals, characters like double quotes can break the HTML structure.
**Action:** Always sanitize dynamic strings (e.g., `const safeName = place.name.replace(/"/g, '&quot;');`) before interpolating them into HTML attributes.
