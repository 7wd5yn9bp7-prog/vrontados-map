## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Contextual ARIA labels for dynamic action buttons
**Learning:** When generating repetitive UI elements like action buttons inside cards (e.g., "Street View", "View on Map"), generic labels create a poor screen reader experience because users lose context of which entity the button acts upon. Also, dynamic strings interpolated into HTML attributes must be properly escaped (e.g., replacing `"` with `&quot;`) to prevent HTML breakage.
**Action:** Always inject contextual information into the `aria-label` of action buttons within repeatable components (e.g., `aria-label="Street View για ${safeName}"`), and ensure variables mapped to attributes are properly string-escaped first.
