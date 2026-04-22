## 2024-05-30 - XSS via innerHTML in Map Cards
**Vulnerability:** High-priority Cross-Site Scripting (XSS) risk from injecting unescaped object properties (`place.name`, `place.description`) into the DOM via `innerHTML`.
**Learning:** Utilizing `innerHTML` with dynamic data, even if currently sourced from static arrays, creates an immediate vector for XSS if the data source is ever updated to an external API. This applies comprehensively across the application, including third-party configurations like Google Maps `InfoWindow`.
**Prevention:** Always construct UI elements securely using the DOM API (`document.createElement`) and assign content via safe properties like `textContent` instead of relying on string templating for HTML injection.
