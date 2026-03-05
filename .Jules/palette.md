## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Contextual ARIA labels for dynamic lists
**Learning:** When generating repeating interactive elements (like "Street View" or "View on Map" buttons) dynamically via JavaScript in list components or Map InfoWindows, screen readers lack context if the buttons have identical text.
**Action:** Always provide context-specific `aria-label`s for dynamic list action buttons, incorporating the name of the entity they relate to (e.g., `aria-label="Street View για ${safeName}"`), ensuring the dynamic string is properly sanitized to prevent attribute breakage.
