## 2026-05-20 - Prevent XSS in innerHTML
**Vulnerability:** Untrusted user input (place data) was concatenated directly into HTML strings and rendered via `innerHTML` and Google Maps `InfoWindow` content, leading to XSS.
**Learning:** Even statically provided arrays of objects (like `places`) should be treated as untrusted data when rendering to the DOM, as their sources might become dynamic later.
**Prevention:** Always escape user input before injecting it into `innerHTML`, or prefer using safer DOM manipulation methods like `document.createElement()` and `textContent`.
