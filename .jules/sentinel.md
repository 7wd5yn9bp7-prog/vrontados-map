## 2026-05-22 - Prevent XSS in Map InfoWindows and Cards
**Vulnerability:** XSS risk due to dynamic strings directly embedded in `.innerHTML` and template literals without sanitization.
**Learning:** The Google Maps InfoWindow and DOM generation templates relied on direct string interpolation of potentially unsafe content, which can be mitigated securely without completely rewriting templates into complex DOM nodes.
**Prevention:** Use a concise `escapeHTML` helper function utilizing `document.createElement('div')` and `textContent` to safely sanitize dynamic content before insertion via `.innerHTML`.
