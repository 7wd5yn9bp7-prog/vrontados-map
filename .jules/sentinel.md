## 2026-05-30 - Prevent XSS in HTML template strings
**Vulnerability:** Template strings injected directly into `innerHTML` without escaping, causing XSS vulnerability.
**Learning:** Even though creating DOM elements directly is safer, adding an `escapeHTML` helper (using `document.createElement('div')` and `textContent`) is a clean, secure, and efficient alternative when templates are complex.
**Prevention:** Always escape dynamic data before interpolating into `innerHTML`.
