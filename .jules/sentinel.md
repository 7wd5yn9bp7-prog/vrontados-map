
## 2026-07-08 - Hardcoded API Key in Static Frontend
**Vulnerability:** A hardcoded Google Maps API key was exposed in the static `index.html` frontend file.
**Learning:** Storing secrets in static files exposes them to clients and version control, leading to potential unauthorized access and quota abuse.
**Prevention:** Use an environment variable and a runtime `docker-entrypoint.sh` script to dynamically inject secrets into static files during container startup.
