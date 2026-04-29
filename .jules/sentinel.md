## 2024-05-18 - Prevent XSS in Third-Party Configs
**Vulnerability:** Google Maps `InfoWindow` and dynamic DOM insertions (`innerHTML`) used template literals without sanitization, risking XSS if place data is manipulated.
**Learning:** Secondary contexts like third-party library configurations (e.g., `google.maps.InfoWindow` content fields) are frequently overlooked injection points that require the same security care as direct DOM manipulations.
**Prevention:** Use secure `document.createElement` and `textContent` instead of string-based templates for all dynamic content rendering, including third-party objects.
