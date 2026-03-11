## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Sanitizing Dynamic ARIA Labels
**Learning:** When injecting dynamic entity names (like place names) into `aria-label` attributes via JavaScript template literals, characters like double quotes (e.g., in `Βιβλιοθήκη "Άγιος Αγαπητός"`) can break the HTML attribute parsing, rendering the label invalid and creating malformed DOM elements.
**Action:** Always sanitize dynamic strings before using them in HTML attributes within template literals. For example, use `const safeName = entity.name.replace(/"/g, '&quot;');` to prevent attribute breakage.
