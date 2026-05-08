## 2026-05-08 - Prevent XSS with Document Elements
**Vulnerability:** Cross-Site Scripting (XSS) risk via unsafe innerHTML assignments with interpolated variables (e.g., place.name, place.description) in components and third-party configurations like Google Maps InfoWindow.
**Learning:** Using innerHTML with dynamic data exposes the application to DOM-based XSS, even in secondary contexts like InfoWindow content properties.
**Prevention:** Always use secure document manipulations (like document.createElement and textContent) instead of innerHTML for dynamically rendering user-controlled or interpolated content. Map inline event handlers to properties (e.g., onclick).
