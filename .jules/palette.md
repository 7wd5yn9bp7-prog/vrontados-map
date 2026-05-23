## 2026-05-23 - Focus Visible Styles for Custom Buttons
**Learning:** In highly customized interfaces without default browser focus styles (or where default styles are hard to see against custom backgrounds), interactive elements like buttons require explicit `:focus-visible` CSS rules. Relying solely on hover states excludes keyboard users.
**Action:** Always include a distinct `box-shadow` or `outline` in `:focus-visible` for custom buttons to ensure clear keyboard navigation visibility without disrupting mouse interactions.
