## 2026-05-31 - Prevent XSS in HTML templates
**Vulnerability:** XSS vulnerability in innerHTML assignments where user inputs were interpolated directly.
**Learning:** Using `document.createElement` to construct nodes or a small `escapeHTML` helper using `textContent` is a valid, secure, and efficient alternative.
**Prevention:** Always escape user input before assigning it to `innerHTML` or use `textContent` directly.
