## 2026-06-02 - [Static App Secret Injection Pattern]
**Vulnerability:** Google Maps API key was hardcoded directly in the static `index.html` file.
**Learning:** For static applications (like this Nginx/HTML setup), secrets cannot be securely loaded at build time without leaking them in the image. The pattern to securely handle secrets is to use a placeholder in the static files and inject the environment variables via a startup command (e.g., `sed`) before starting the web server.
**Prevention:** Never hardcode secrets in static frontend files. Use the runtime injection pattern with an environment variable (e.g., `$GOOGLE_MAPS_API_KEY`) and a custom entrypoint or CMD command in the Docker container.
