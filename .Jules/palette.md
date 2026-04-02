## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2025-04-02 - Nested Interactive Elements Anti-Pattern
**Learning:** Adding `role="button"` to container cards (like `.place-card`) that contain inner interactive elements (like buttons) creates an accessibility anti-pattern. Screen readers hide the inner content, and nested focusable elements violate ARIA rules.
**Action:** Remove `role="button"` and `tabindex` from containers with inner buttons. Instead, rely on inner semantic buttons for keyboard actions and use `:focus-within` on the container for visual focus feedback.
