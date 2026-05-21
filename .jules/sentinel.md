## 2026-05-21 - Mitigate XSS in innerHTML Templates
**Vulnerability:** The application constructs DOM elements by interpolating untrusted data properties (`place.name`, `place.description`) directly into string templates assigned to `.innerHTML` without sanitization. This allows XSS if the data is dynamically loaded.
**Learning:** Vanilla JS applications often lack built-in sanitization, making `innerHTML` risky when interpolating external variables.
**Prevention:** Always use a helper function like `escapeHTML` (using `document.createElement('div')` and `.textContent`) to sanitize strings before interpolating them into HTML templates.
