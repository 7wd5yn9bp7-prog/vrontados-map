## 2026-06-14 - Secure Google Maps API Key in Static Frontend
**Vulnerability:** Hardcoded API key in static HTML served via Nginx.
**Learning:** For static sites deployed via Nginx (without a Node.js backend), API keys cannot be injected natively using environment variables at build time without a framework.
**Prevention:** Use a Docker entrypoint script and `sed` to dynamically replace placeholders in static files with environment variables at runtime before starting the Nginx server.
