## 2026-05-26 - Added Global Button Focus Styles
**Learning:** Found multiple icon buttons and map controls that completely lacked keyboard focus styles, making them inaccessible for keyboard navigation. Adding a global `button:focus-visible` ensures all buttons receive a consistent, accessible focus ring.
**Action:** Consistently verify that custom UI buttons (like map overlays and sidebars) inherit or explicitly define a clear `:focus-visible` state to maintain keyboard accessibility across the interface.
