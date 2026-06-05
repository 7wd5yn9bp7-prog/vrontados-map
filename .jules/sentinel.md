## 2026-06-05 - Remove hardcoded API key and replace with placeholder
**Vulnerability:** A Google Maps API key was hardcoded in `index.html`.
**Learning:** Hardcoding secrets like API keys in static frontend files (like `index.html`) poses a severe security risk as they can be extracted by any user or scraper viewing the page source. In this Dockerized setup, it's better to use a placeholder and substitute it at runtime.
**Prevention:** Never commit API keys to version control. Use a Docker entrypoint script to replace placeholders in static files with environment variables securely at container startup.
