## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Dynamic ARIA Labels in Template Literals
**Learning:** Dynamic action buttons require localized ARIA labels that include the target entity's name (e.g., 'Street View για ${place.name}'). When injecting these dynamic strings via JavaScript template literals into HTML attributes, they must be sanitized (e.g., replacing double quotes) to prevent attribute breakage.
**Action:** When adding ARIA labels inside dynamic HTML template strings, create a sanitized variable like `const safeName = place.name.replace(/"/g, '&quot;');` and use it for the ARIA label injection.
