## 2026-05-24 - Added Global Focus Visible Styles for Buttons
**Learning:** Found that custom-styled buttons in this app lacked explicit keyboard focus indicators (like outline or box-shadow), making keyboard navigation difficult for users.
**Action:** Always add a global `button:focus-visible` rule (or use utility classes if available) to ensure all interactive elements display a clear, accessible focus state when navigated via keyboard.
