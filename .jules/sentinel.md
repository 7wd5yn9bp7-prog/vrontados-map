
## 2026-07-03 - Dynamic Environment Variable Injection in Static Nginx Frontends
**Vulnerability:** Hardcoded API key (e.g., Google Maps API) in the static HTML frontend exposed a critical secret.
**Learning:** Static frontend files served by Nginx in Docker cannot natively read environment variables at runtime.
**Prevention:** Implement a `docker-entrypoint.sh` script that uses `sed` to replace placeholder strings in the HTML files with the actual environment variable values before executing the main Nginx process (`exec "$@"`).
