## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-24 - Explicit Focus Indicators for Buttons
**Learning:** Native `button` elements often lack clear, high-contrast focus rings out of the box, especially when custom backgrounds or borders are applied. Relying solely on default browser outlines can cause accessibility issues.
**Action:** Ensure all interactive elements, particularly native `button`s, have explicit `:focus-visible` styles with sufficient contrast (e.g., using `box-shadow`) to support clear keyboard navigation visibility.
