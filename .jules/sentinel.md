## 2026-06-24 - Secure Frontend API Keys via Docker Entrypoint
**Vulnerability:** Hardcoded Google Maps API key in static `index.html` frontend file.
**Learning:** For static sites deployed via Nginx (no backend server), sensitive API keys cannot be safely hardcoded or easily supplied via frontend build variables. They require a runtime injection mechanism to maintain an immutable container image while supporting different environment configurations.
**Prevention:** Use a Docker entrypoint script to substitute placeholder strings (e.g., `__API_KEY__`) in static frontend files with environment variables at runtime before starting the Nginx server.
