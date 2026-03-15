## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-03-15 - Contextual Button ARIA Labels & Escaping Quotes
**Learning:** Dynamic strings injected into HTML attributes (like `aria-label`) via JavaScript template literals must be sanitized (e.g., using a variable `const safeName = place.name.replace(/"/g, '&quot;')`) to prevent attribute breakage from characters like double quotes. Additionally, dynamic action buttons (like "Street View") require localized ARIA labels including the target entity's name (e.g., 'Street View για ${place.name}') to ensure context is accessible for screen reader users.
**Action:** Always sanitize dynamic content using `.replace(/"/g, '&quot;')` or similar HTML encoding before using it within HTML attribute string templates, and ensure that visually generic buttons have specific, contextual `aria-label` attributes.
