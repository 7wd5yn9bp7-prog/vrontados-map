## 2026-06-11 - Hardcoded Google Maps API Key
**Vulnerability:** Hardcoded Google Maps API key (AIza...) in public `index.html`.
**Learning:** Static frontend apps often embed API keys during development, which poses a severe risk when committed to source control.
**Prevention:** Use environment variables and a Docker entrypoint script to dynamically inject keys into static assets at container runtime.
