## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-11 - Global Focus Styles
**Learning:** This interactive map application lacked a global focus indicator for keyboard navigation on native buttons and links, relying heavily on custom mouse hover styles instead.
**Action:** Always verify if a global `:focus-visible` outline needs to be established at the root CSS level (`button:focus-visible, a:focus-visible`) to ensure WCAG 2.4.7 compliance across all standard interactive elements, while overriding it specifically for complex custom components.
