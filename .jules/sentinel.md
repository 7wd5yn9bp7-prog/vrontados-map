## $(date +%Y-%m-%d) - Hardcoded Google Maps API Key in index.html

**Vulnerability:** A Google Maps API key was hardcoded in `index.html`.
**Learning:** Hardcoding API keys in frontend files makes them accessible to anyone.
**Prevention:** Use an environment variable to pass the API key at runtime. For a static frontend served via Nginx (without a backend server), use a Docker entrypoint script (e.g., with `sed`) to replace placeholders in static files with environment variables at runtime before starting the server.
