## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-10-24 - Nested Interactive Elements Anti-Pattern
**Learning:** Applying `role="button"` and `tabindex="0"` to a container (like `.place-card`) that already contains interactive elements (like buttons) creates an anti-pattern that violates ARIA rules and breaks screen reader navigation.
**Action:** Remove structural ARIA roles/labels from the container. Instead, use `:focus-within` for visual focus feedback and ensure inner actions are represented by semantic `<button>` elements.
