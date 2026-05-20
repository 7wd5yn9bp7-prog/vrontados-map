## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-05-20 - Global Button Focus States
**Learning:** Native `button` elements across the application lack consistent, visible focus states when navigating via keyboard, reducing accessibility.
**Action:** When implementing custom styling for focusable elements, always ensure global `button:focus-visible` rules are defined using standard design system focus rings (e.g., `box-shadow: 0 0 0 3px ...`) to maintain accessibility across all interactive components.
