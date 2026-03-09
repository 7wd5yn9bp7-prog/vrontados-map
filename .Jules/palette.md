## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Contextual ARIA labels for dynamic lists
**Learning:** Screen readers announce repetitive, non-descriptive labels like "Street View, button" or "View on Map, button" when reading dynamic lists or interactive cards.
**Action:** Always inject contextual `aria-label` attributes (e.g., `aria-label="Street View για ${safeName}"`) into action buttons within dynamic lists to provide descriptive meaning. Ensure dynamic strings are properly encoded to prevent attribute breakage (e.g., escaping quotes).
