## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.
## 2024-04-16 - Focus Indicators for Custom Components
**Learning:** Custom UI components using techniques like glassmorphism frequently override or obscure default browser focus indicators, breaking keyboard accessibility.
**Action:** Implement global `:focus-visible` rules using prominent box-shadows (that don't interfere with layout) to guarantee focus visibility across all interactive elements.
