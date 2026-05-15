## 2024-05-15 - Missing Focus Visible on Buttons
**Learning:** Found multiple custom buttons (`.map-btn`, `.street-view-btn`, etc.) lacking explicit keyboard focus indicators (`:focus-visible`), which makes keyboard navigation difficult. Adding a global `button:focus-visible` rule using the established `box-shadow` design pattern ensures all current and future buttons are accessible.
**Action:** Always verify that interactive custom components have explicit `:focus-visible` styles that match the app's design system when relying on generic semantic elements.
