## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-04-07 - Resolve nested interactive element anti-pattern
**Learning:** Adding role="button" and tabindex="0" to generic container elements that contain inner interactive elements (like buttons or links) creates a nested interactive element anti-pattern, violating ARIA rules and hiding inner content from screen readers.
**Action:** Remove interactive properties from the container itself, provide semantic inner buttons for the actions, and rely on event bubbling. Use the `:focus-within` CSS pseudo-class on the container to maintain visual focus indicators for keyboard users.
