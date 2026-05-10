## 2024-05-24 - DOM-based XSS via innerHTML in Google Maps Configurations
**Vulnerability:** Dynamic application state (`place.name`, `place.description`) was directly interpolated into HTML strings and passed to Google Maps `InfoWindow` and custom UI elements via `innerHTML`.
**Learning:** `innerHTML` vulnerability patterns often extend beyond typical frontend components to include secondary contexts like third-party library configurations (e.g., Google Maps `InfoWindow` content fields), leading to partial security fixes if overlooked.
**Prevention:** Always comprehensively replace all `innerHTML` assignments with secure programmatic DOM generation (`document.createElement` and `.textContent`), including those embedded in map configurations or third-party properties.
