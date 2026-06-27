
## 2026-06-27 - Hardcoded API Keys in Static Sites
**Vulnerability:** Hardcoded Google Maps API key in index.html.
**Learning:** Static sites deployed via Docker can still dynamically inject secrets at runtime by utilizing a custom entrypoint script that replaces placeholders with environment variables before starting the web server.
**Prevention:** Use an environment variable substitution step in the Docker entrypoint and pass secrets securely during deployment rather than committing them in source code.
