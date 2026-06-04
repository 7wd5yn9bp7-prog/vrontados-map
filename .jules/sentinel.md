## 2026-06-04 - Hardcoded API Key Exposure
**Vulnerability:** A Google Maps API key was hardcoded directly in the static `index.html` file (`AIzaSy...`).
**Learning:** Hardcoding credentials, even frontend ones, in version control can lead to unauthorized usage and quota exhaustion. Static files served by Docker need a runtime injection mechanism to handle environment variables.
**Prevention:** Use an entrypoint script (e.g., `/docker-entrypoint.d/` in Nginx) to dynamically inject environment variables into static files at container startup, and maintain placeholders in source control.
