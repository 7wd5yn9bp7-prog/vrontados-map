## 2026-06-18 - Hardcoded API Key in Static HTML
**Vulnerability:** A hardcoded Google Maps API key was found directly in `index.html`.
**Learning:** In purely static frontend applications served via Nginx (without a backend server), injecting environment variables requires intercepting the container startup process.
**Prevention:** Use a Docker entrypoint script (e.g., with `sed`) to replace placeholders in static files with environment variables at runtime before starting the web server.
