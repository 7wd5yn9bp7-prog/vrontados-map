## 2026-06-15 - Hardcoded Google Maps API Key in Public File
**Vulnerability:** A hardcoded Google Maps API Key (AIzaSyDp2IT1eDBenf32sx9wK9itoLgN6JjEHBw) was found directly in index.html.
**Learning:** For frontend applications served dynamically (e.g. via Nginx on Cloud Run), secrets shouldn't be baked into the static source files. Even if an API Key is meant to be used by the client, hardcoding limits flexibility across environments and risks exposing untracked dev/production keys.
**Prevention:** Use a runtime configuration approach, like an environment variable injected via a Docker entrypoint script (e.g., using sed to replace __GOOGLE_MAPS_API_KEY__), instead of hardcoding secrets in source control.
