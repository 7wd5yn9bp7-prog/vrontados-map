## 2026-06-30 - Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key was exposed in `index.html`.
**Learning:** Static files served by Nginx in Docker require dynamic injection of environment variables at runtime via an entrypoint script, rather than building the key into the image or hardcoding it in the source.
**Prevention:** Use placeholder strings in static frontend files (e.g., `__GOOGLE_MAPS_API_KEY__`) and inject the actual key using `sed` in a `docker-entrypoint.sh` script when the container starts.
