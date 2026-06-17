## 2026-06-17 - Securing Hardcoded Google Maps API Key
**Vulnerability:** A valid Google Maps API key (`AIzaSyDp2IT1eDBenf32sx9wK9itoLgN6JjEHBw`) was hardcoded directly in the static `index.html` file, making it publicly accessible and vulnerable to abuse and unauthorized quota consumption.
**Learning:** In static frontend applications deployed via Nginx containers, API keys are often incorrectly hardcoded because there's no backend server to dynamically inject environment variables at runtime.
**Prevention:** Use a Docker entrypoint script to intercept the container startup. The entrypoint can use `sed` to replace a placeholder string in the static HTML files with the environment variable value before passing execution to Nginx, keeping the key out of source control.
