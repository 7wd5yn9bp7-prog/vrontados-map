## 2026-06-19 - Secure API Keys in Static Nginx Apps
**Vulnerability:** A Google Maps API key was hardcoded directly in `index.html`, exposing it to source control.
**Learning:** For static frontend applications served via Nginx (without a backend), API keys cannot be safely handled via simple environment variables in source files. They must be injected at runtime.
**Prevention:** Use a Docker entrypoint script (e.g., with `sed`) to replace placeholders in static files with environment variables before starting the Nginx server.
