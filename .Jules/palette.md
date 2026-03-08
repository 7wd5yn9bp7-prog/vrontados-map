## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-11-10 - Action Buttons Context Accessibility
**Learning:** Action buttons like "Street View" or "Δείτε στον Χάρτη" inside repeated components (like place/gallery cards) lacked unique context, causing screen readers to announce identical, ambiguous labels multiple times.
**Action:** Ensure that dynamic action buttons repeated across cards use specific, dynamic `aria-label` attributes incorporating the entity name (e.g. `aria-label="Street View για ${safeName}"`) to provide context for screen reader users. Use a sanitized name (`place.name.replace(/"/g, '&quot;')`) to prevent HTML attribute breakage.
