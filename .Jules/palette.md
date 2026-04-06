## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-04-06 - Fixing nested interactive element anti-pattern
**Learning:** Adding `role="button"` and `tabindex="0"` to a container (like `.place-card`) that also contains inner interactive elements (like the Street View button) creates an accessibility anti-pattern. Screen readers struggle with nested interactive elements.
**Action:** Removed container-level interactive attributes and replaced them with a dedicated inner `<button>` that natively handles focus and keyboard interactions, and bubbles the click event up. Replaced `.place-card:focus-visible` with `.place-card:focus-within` to maintain visual focus state on the entire card.
