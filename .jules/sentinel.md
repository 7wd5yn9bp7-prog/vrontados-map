## 2024-03-06 - Prevent Hardcoded API Keys in Static Frontend

**Vulnerability:** A hardcoded Google Maps API key was found directly in `index.html`. This exposes the API key to anyone who views the source code, potentially leading to unauthorized usage, quota exhaustion, and unexpected billing charges. Since the application is served statically (via Nginx or a simple HTTP server), standard backend environment variable injection is not natively supported.

**Learning:** Static frontend applications cannot rely on standard `.env` patterns because they lack a runtime server process to parse them and serve them to the client. Embedding secrets in HTML or JS files during build time means the secrets end up in the final distributed artifacts, which are publicly accessible.

**Prevention:** Implement a runtime configuration injection pattern.
1. Move configuration variables to a separate file (e.g., `config.js`) that assigns them to a global object (`window.CONFIG`).
2. Add `config.js` to `.gitignore` to ensure secrets are never committed.
3. Provide a template file (e.g., `config.example.js`) with placeholder values.
4. Modify the application entrypoint (e.g., `docker-entrypoint.sh` for Docker containers) to generate `config.js` from environment variables *at runtime* when the container starts.
5. In local development, developers must manually copy `config.example.js` to `config.js` and provide their local keys.
6. The frontend code must read keys from `window.CONFIG` and gracefully handle missing or default placeholder values.
