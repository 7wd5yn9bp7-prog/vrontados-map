## 2026-07-04 - Hardcoded Google Maps API Key
**Vulnerability:** Hardcoded Google Maps API key found in the frontend source code.
**Learning:** API keys should not be hardcoded in static HTML files, even if intended to be public, to prevent unauthorized reuse and potential quota exhaustion. In a containerized static site, dynamic injection is required.
**Prevention:** Implement an entrypoint script to dynamically inject environment variables (like `GOOGLE_MAPS_API_KEY`) into the static files at container startup, ensuring secrets remain configurable and secure.
