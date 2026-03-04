## 2024-03-04 - [CRITICAL] Hardcoded Google Maps API Key in HTML
**Vulnerability:** A hardcoded Google Maps API key (`AIza...`) was discovered embedded directly in the `<script>` tag of `index.html`.
**Learning:** Hardcoding API keys in frontend files exposes them to unauthorized use, potentially leading to quota exhaustion or unexpected billing charges. Since the project uses Docker/Nginx, environment variables were not being properly injected at runtime.
**Prevention:** Use a runtime configuration injection pattern. A `.gitignore`d `config.js` file should be dynamically populated via a custom `docker-entrypoint.sh` script using environment variables, and the frontend should load this configuration before dynamically injecting the API script.
