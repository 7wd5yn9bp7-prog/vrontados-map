## 2024-05-15 - Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key (AIza...) was found in `index.html`.
**Learning:** Storing API keys directly in source control or frontend code exposes them to misuse, potentially leading to unauthorized quota usage or billing. In a Dockerized Nginx environment, environment variables must be injected dynamically at runtime since Nginx doesn't natively parse environment variables in static HTML.
**Prevention:** Remove the hardcoded key from `index.html` and replace it with a placeholder (e.g., `__GOOGLE_MAPS_API_KEY__`). Modify the Dockerfile to inject the API key at runtime using a startup script (like `envsubst` or `sed`) before starting the Nginx server.
