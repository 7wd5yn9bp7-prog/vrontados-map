## 2024-05-15 - [CRITICAL] Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key (`AIza...`) was discovered in `index.html`. This exposes the API key to anyone viewing the source code, potentially leading to unauthorized usage, quota exhaustion, and financial charges.
**Learning:** Storing sensitive information like API keys directly in client-side HTML or JS files is a critical vulnerability. Even if the key is restricted, it should not be committed to version control or directly served in static files.
**Prevention:**
1. **Dynamic Injection:** Use a configuration file (`config.js`) that is not tracked by Git (`.gitignore`).
2. **Environment Variables:** For deployment, inject the API key using environment variables at runtime. In Docker environments, an entrypoint script (`docker-entrypoint.sh`) can read the environment variable and generate the `config.js` file before starting the server.
3. **Template/Placeholder:** Provide a `config.example.js` with placeholder values for local development.
4. **Validation:** Ensure the client-side code checks for the existence and validity of the key before using it, gracefully handling errors if it's missing or invalid.