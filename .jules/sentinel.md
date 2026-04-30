## 2024-05-24 - DOM-based XSS via innerHTML and Google Maps InfoWindow
**Vulnerability:** DOM-based XSS using `innerHTML` and unsanitized string interpolation, specifically affecting dynamically generated gallery cards, place cards, and the Google Maps `InfoWindow` `content` parameter.
**Learning:** Hardcoding string interpolation of unverified content into `innerHTML` or library components (like Google Maps) allows script injection. Specifically, `InfoWindow` evaluates HTML strings.
**Prevention:** Always use safe DOM APIs like `document.createElement()` and assign content to `textContent` instead of generating markup via strings.
