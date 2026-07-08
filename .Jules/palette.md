## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2026-07-08 - Prevent Global Outline Conflict with Custom Focus Indicators
**Learning:** When adding a global `:focus-visible` fallback style to an application, interactive components that already implement specific custom focus indicators (such as `box-shadow`) will inadvertently display a double focus ring, breaking visual harmony.
**Action:** When defining global `:focus-visible` rules, always review existing focus states on interactive components (like cards or buttons) and explicitly set `outline: none !important;` on those specific components to safely isolate the custom focus indicator from the global fallback.
