## 2026-05-29 - Fix XSS Vulnerability in innerHTML templates
**Vulnerability:** XSS vulnerability through unsanitized user input in innerHTML templates.
**Learning:** In purely static frontend applications where template systems (like React/Vue) aren't available, direct assignment to `innerHTML` poses a high XSS risk if the content is dynamic.
**Prevention:** Always use a concise `escapeHTML` helper function (using `document.createElement('div')` and `textContent`) before injecting dynamic text into `innerHTML`.
