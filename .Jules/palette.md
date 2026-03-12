## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Dynamic Action Buttons Accessibility
**Learning:** Icon-heavy or repetitive action buttons generated dynamically inside lists or grids (like "Street View" or "Show on Map" for each location) lack context for screen reader users if they all have the same visual text or no unique identifiers.
**Action:** When generating dynamic lists or cards with action buttons, always inject a localized `aria-label` that includes the specific item's name (e.g., `aria-label="Street View για ${safeName}"`), ensuring that variables are properly sanitized (e.g., escaping quotes) before insertion into HTML attributes.
