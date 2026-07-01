## 2026-07-01 - Hardcoded Google Maps API key in frontend
**Vulnerability:** Hardcoded Google Maps API key in index.html
**Learning:** Hardcoding API keys in frontend source files makes them available in the repository and exposes them to unauthorized use. While some frontend keys must be public, they should be injected at build or runtime (e.g., via Docker entrypoint) to prevent committing secrets to source control.
**Prevention:** Use environment variables and runtime injection for configuration and secrets.
