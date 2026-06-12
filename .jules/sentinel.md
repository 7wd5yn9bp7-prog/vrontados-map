## 2026-06-12 - Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key was found in the frontend source code (`index.html`).
**Learning:** Static site deployments without backend services often lead developers to embed keys in the client bundle.
**Prevention:** Use a runtime environment variable replacement via a Docker entrypoint script (e.g., `sed`) before serving the static files, keeping secrets out of the codebase.
