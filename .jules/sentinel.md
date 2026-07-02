## 2026-07-02 - Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API Key (`AIzaSyDp...`) was found in the static `index.html` file.
**Learning:** Hardcoding API keys in frontend files exposes them to anyone who views the source code, potentially leading to unauthorized usage and quota exhaustion. Since this is deployed via a Docker container (using Nginx), environment variables are not natively substituted into static files by default.
**Prevention:** Replace hardcoded keys with a placeholder (e.g., `GOOGLE_MAPS_API_KEY_PLACEHOLDER`) in the source code. Use a custom Docker entrypoint script to substitute the placeholder with the actual value from an environment variable (`$GOOGLE_MAPS_API_KEY`) at runtime before starting the web server.
