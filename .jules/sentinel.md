## 2026-06-28 - Remove Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key was exposed in the frontend `index.html` source code.
**Learning:** Static frontend applications served via Nginx require dynamic environment variable injection at runtime (e.g., via Docker entrypoint) to securely provide API keys without hardcoding them in the build artifact.
**Prevention:** Use a placeholder string in the frontend source code and replace it with an environment variable using `sed` in a Docker entrypoint script.
