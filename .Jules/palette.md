## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-10-24 - Avoid Nested Interactive Elements
**Learning:** Adding `role="button"` to a container (like `.place-card`) that already contains interactive elements (like a Street View button) creates an anti-pattern that violates ARIA rules and hides inner content from screen readers.
**Action:** Remove `role="button"` from the container. Instead, use a semantic inner button (e.g., "📍 Στον Χάρτη") to trigger the container's primary action, and use `:focus-within` on the container for visual keyboard feedback.
