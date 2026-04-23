## 2024-05-24 - Refactoring Insecure innerHTML in DOM and Third-Party API Configurations
**Vulnerability:** Cross-Site Scripting (XSS) via insecure `innerHTML` and template literal interpolation in both native DOM elements and Google Maps `InfoWindow` content fields.
**Learning:** Unsanitized data interpolation often hides in secondary contexts like third-party library configuration objects (`content` property in `google.maps.InfoWindow`), making partial security fixes common if only native DOM elements (like `card.innerHTML`) are reviewed.
**Prevention:** Consistently use `document.createElement` manipulations and `.textContent` for dynamic data insertion across both native DOM nodes and external API structures that accept DOM nodes.
