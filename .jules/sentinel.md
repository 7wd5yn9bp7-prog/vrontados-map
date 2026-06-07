## 2026-06-07 - Prevent hardcoded secrets in static files
**Vulnerability:** A hardcoded Google Maps API key was found in `index.html`. This could expose the key if the repository is public or if a user accesses the file directly.
**Learning:** Static frontend applications served via Nginx often lack a build process where environment variables can be injected. Consequently, secrets are sometimes mistakenly hardcoded.
**Prevention:** Use a placeholder string (e.g., `__GOOGLE_MAPS_API_KEY__`) in the static HTML file and use a custom entrypoint command in the `Dockerfile` (e.g., `sed`) to replace the placeholder with the value of an environment variable (`$GOOGLE_MAPS_API_KEY`) at container runtime before starting the web server.
