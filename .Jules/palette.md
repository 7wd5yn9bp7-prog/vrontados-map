## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-10-25 - Interactive Cards Nested Elements Anti-Pattern
**Learning:** The previous learning (2024-10-24) caused a nested interactive element anti-pattern by applying role="button" to a container that also has inner buttons. This violates ARIA rules.
**Action:** Do NOT apply role="button" or aria-label to container cards with inner interactive elements. Instead, provide semantic inner `<button>` elements for actions and use `:focus-within` CSS for keyboard visual feedback.
