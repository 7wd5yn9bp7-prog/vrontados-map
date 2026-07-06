## 2026-07-06 - Remove hardcoded Google Maps API key
**Vulnerability:** The Google Maps API key was hardcoded directly in the frontend HTML, exposing it to anyone viewing the source code.
**Learning:** In static frontend applications served via Docker, hardcoded secrets cannot be easily hidden by the backend. They need to be injected at runtime into the static files or served by a backend proxy.
**Prevention:** Use an environment variable placeholder in the static source code (e.g., `__GOOGLE_MAPS_API_KEY__`) and utilize a Docker entrypoint script with `sed` to dynamically inject the actual secret from environment variables at container startup.
