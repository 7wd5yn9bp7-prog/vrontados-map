## 2026-06-23 - Securing API Keys in Static Nginx Apps
**Vulnerability:** A Google Maps API key was hardcoded in the static `index.html` file, exposing it to source control.
**Learning:** In a completely static application served by Nginx (without a backend Node server), securing API keys requires injecting them at container runtime.
**Prevention:** Use a Docker entrypoint script (e.g., `docker-entrypoint.sh`) to run a `sed` command that replaces a placeholder string in the static files with an environment variable before executing the main `nginx` command. This prevents secrets from being committed to the repository while keeping the frontend functional.
