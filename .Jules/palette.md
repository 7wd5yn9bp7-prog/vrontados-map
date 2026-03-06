## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Contextual ARIA Labels for Dynamic Action Buttons
**Learning:** Buttons inside dynamically generated lists, cards, and Info Windows (like "Street View" or "Show on Map") lack context when read by a screen reader out-of-flow. Also, when using template literals to inject names with quotes (like 'Βιβλιοθήκη "Άγιος Αγαπητός"') directly into HTML attributes, the quotes will break the markup.
**Action:** When generating repeated action buttons, always apply localized `aria-label`s containing the target entity's name (e.g., `aria-label="Street View για ${safeName}"`). Ensure the name is sanitized before injection: `const safeName = place.name.replace(/"/g, '&quot;');`.
