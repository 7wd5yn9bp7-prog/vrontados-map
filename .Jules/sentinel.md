## 2026-05-17 - XSS Vulnerability in Google Maps InfoWindow
**Vulnerability:** Use of innerHTML in google.maps.InfoWindow content fields, renderGalleryCards, and renderPlaceCards exposes the application to Cross-Site Scripting (XSS).
**Learning:** Even third-party configurations like Google Maps InfoWindow can be vectors for XSS if they accept unescaped HTML strings via content properties. Inline event handlers within such templates must be carefully translated into programmatic DOM event listeners.
**Prevention:** Always use document.createElement and set textContent instead of innerHTML to construct dynamic DOM nodes, especially when third-party libraries require DOM structures.
