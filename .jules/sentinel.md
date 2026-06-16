## 2026-06-16 - Securing API Keys in Static SPA Deployments
**Vulnerability:** Hardcoded Google Maps API Key found in `index.html`. Committing secrets to source control allows unauthorized access and potential financial/quota abuse.
**Learning:** In purely static frontend applications served by Nginx without a dynamic backend, environment variables cannot be natively injected at runtime. Developers often resort to hardcoding keys as a workaround.
**Prevention:** Use a Docker entrypoint script to substitute placeholders (e.g., `__GOOGLE_MAPS_API_KEY__`) in static files with actual environment variables via `sed` before starting the Nginx process.
