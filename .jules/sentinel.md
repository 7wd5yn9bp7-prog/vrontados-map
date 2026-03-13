## 2024-05-24 - API Key Runtime Injection
**Vulnerability:** Google Maps API key was hardcoded in `index.html`.
**Learning:** Hardcoding secrets in frontend code exposes them directly to users. Additionally, when Dockerizing static sites (like Nginx), secrets cannot be securely injected at build time without persisting in the image layers.
**Prevention:** Use a runtime configuration approach for static sites. Create a `config.js` with placeholders and use a Docker entrypoint script (e.g., `docker-entrypoint.sh`) with `sed` to replace placeholders with environment variables at container startup. Then, dynamically load dependent scripts (like Google Maps API) using the injected configuration.
