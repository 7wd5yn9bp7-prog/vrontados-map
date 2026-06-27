## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2026-06-27 - Add global focus indicators for keyboard navigation
**Learning:** Adding a global `:focus-visible` style significantly improves keyboard navigation accessibility by providing a clear, consistent focus indicator across the application without affecting mouse users. However, it's crucial to explicitly set `outline: none !important;` on elements that implement their own custom focus indicators (e.g., using `box-shadow`) to prevent the global outline from clashing with or overriding the custom visual state.
**Action:** When applying a global focus indicator, audit interactive components for custom focus states and selectively disable the global outline where necessary using `!important`.
