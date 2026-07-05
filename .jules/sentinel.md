
## 2026-07-05 - Hardcoded API Key in Static Frontend
**Vulnerability:** A hardcoded Google Maps API key was found in index.html.
**Learning:** Static files cannot use process.env directly. They must be injected dynamically when the container starts.
**Prevention:** Use a docker-entrypoint.sh script to replace placeholder strings with environment variables via sed before starting the web server.
