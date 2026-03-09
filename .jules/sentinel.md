## 2024-05-24 - [CRITICAL] Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key was found in the `index.html` file within the script tag loading the API.
**Learning:** Hardcoded credentials in frontend files can be easily scraped and abused by attackers. This is a common issue when using APIs that require client-side keys.
**Prevention:**
1. Move the API key to an environment variable.
2. For static frontend apps (like this one using Nginx), inject the key at runtime via a Docker entrypoint script (`docker-entrypoint.sh`). This script reads the environment variable and generates a `config.js` file, which is then loaded by `index.html`.
3. Add a dynamic script loader in `index.html` that reads the key from the generated config and handles errors gracefully if the key is missing or invalid.
4. Ensure `config.js` is ignored in `.gitignore` and provide a `config.example.js` template for local development.