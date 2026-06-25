## $(date +%Y-%m-%d) - Focus Visible Styles for Accessibility
**Learning:** Adding a global `:focus-visible` style ensures keyboard navigation accessibility across all interactive elements, but it can conflict with elements that already use custom focus indicators (like `box-shadow`).
**Action:** When adding global focus styles, explicitly remove the outline (`outline: none !important;`) on elements that already implement their own custom focus states to prevent overlapping visual indicators.
