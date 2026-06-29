## 2026-06-29 - Hardcoded Google Maps API Key
**Vulnerability:** The Google Maps API key was hardcoded in the frontend `index.html` file, exposing it directly in the source control repository.
**Learning:** Hardcoded secrets in static files are difficult to rotate and expose credentials to anyone with access to the source code. A dynamic injection pattern using a placeholder and a Docker entrypoint script allows configuring secrets via environment variables securely at runtime.
**Prevention:** Always use environment variables and runtime configuration injection instead of hardcoding API keys or secrets in static assets or source code.
