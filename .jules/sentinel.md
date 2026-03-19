## 2024-03-19 - Hardcoded API Key in Static HTML
**Vulnerability:** Google Maps API key was hardcoded directly in `index.html`.
**Learning:** Hardcoding secrets in frontend code exposes them immediately and permanently. For static containerized applications where the secret might differ by environment, environment variables cannot be accessed directly by HTML/JS served to the browser.
**Prevention:** Externalize secrets into a configuration file (`config.js`) injected at runtime. Use an entrypoint script (e.g., `docker-entrypoint.sh` with `sed`) to replace a placeholder with the environment variable when the container starts, ensuring the secret remains configurable per environment and isn't baked into the image.
