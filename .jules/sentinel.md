## 2026-06-21 - Securing API Keys in Static Nginx Apps
**Vulnerability:** Hardcoded API keys in frontend source code (index.html) exposed sensitive credentials.
**Learning:** In static frontend applications served by Nginx without a backend server, environment variables cannot be directly injected at build time if the container is meant to be portable across environments (e.g., dev/staging/prod).
**Prevention:** Use a Docker entrypoint script to intercept container startup and use `sed` to dynamically replace placeholder values in static files (like `index.html`) with environment variables at runtime before starting the Nginx server.
