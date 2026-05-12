## 2024-10-24 - Interactive Cards Accessibility
**Learning:** The application uses `div` elements for interactive "cards" (like `.place-card`) without native button semantics.
**Action:** When creating or modifying such cards, always enforce `role="button"`, `tabindex="0"`, `aria-label`, and `keydown` listeners for Enter/Space to ensure keyboard accessibility.

## 2024-05-12 - Missing keyboard focus states for buttons
**Learning:** Found multiple button classes (`.sidebar-toggle`, `.map-btn`, `.street-view-btn`, `.mobile-tab-bar .tab`) that lacked visible keyboard focus states. The native outline is often unappealing and inconsistent across browsers, leading developers to either ignore it or explicitly disable it.
**Action:** Always add a clear, explicit `:focus-visible` state using a `box-shadow` instead of an outline to ensure keyboard accessibility while maintaining visual consistency.
