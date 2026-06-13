## 2026-06-13 - Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key was found in the static frontend `index.html` file, exposing it in source control.
**Learning:** API keys required for frontend scripts in static sites served without a backend must not be committed to source control. Since it's a static site, there is no server-side templating engine natively.
**Prevention:** Use a Docker entrypoint script to substitute environment variables into static files at runtime before the web server starts, keeping source control clear of secrets.
