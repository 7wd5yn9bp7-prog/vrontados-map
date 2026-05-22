## 2024-05-22 - Global Focus-Visible Outline for Buttons
**Learning:** Found that while custom cards had `:focus-visible` styles, standard `<button>` elements (like `.map-btn`, `.sidebar-toggle`) relied on the default browser outline or were missing distinct focus indicators, leading to poor keyboard navigation visibility.
**Action:** Always verify keyboard navigation and focus indicators across all interactive elements, not just custom components. Implemented a global `button:focus-visible` rule matching the design system's focus shadow.
