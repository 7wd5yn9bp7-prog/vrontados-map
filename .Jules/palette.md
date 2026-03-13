## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-10-25 - Dynamic ARIA Label String Injection
**Learning:** When injecting dynamic strings (like place names) into HTML attributes such as `aria-label` using JavaScript template literals, double quotes in the data (e.g., Βιβλιοθήκη "Άγιος Αγαπητός") can break the HTML structure.
**Action:** Always sanitize dynamic strings before attribute injection by replacing double quotes with `&quot;` (e.g., `const safeName = place.name.replace(/"/g, '&quot;');`).
