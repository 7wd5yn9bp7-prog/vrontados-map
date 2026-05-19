## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-05-19 - Button Focus States
**Learning:** Native `button` elements in custom dark themes often rely on default browser outlines that provide poor contrast and inconsistent styling.
**Action:** Always implement explicit, consistent `:focus-visible` styles (such as a high-contrast `box-shadow`) for native buttons to ensure clear visibility during keyboard navigation.
