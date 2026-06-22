## 2026-06-22 - Runtime API Key Injection for Static Frontends
**Vulnerability:** Hardcoded API keys (like Google Maps) in static HTML files are exposed to source control and cannot be securely rotated without rebuilding the entire application.
**Learning:** Static frontend applications served via Nginx without a backend server cannot natively use environment variables at runtime.
**Prevention:** Use a Docker entrypoint script with `sed` to dynamically replace placeholder variables in static files (e.g., `__GOOGLE_MAPS_API_KEY__`) with actual environment variables right before the Nginx server starts.
