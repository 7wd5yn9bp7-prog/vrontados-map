## 2026-06-08 - Hardcoded Client-Side API Keys in Static SPA
**Vulnerability:** A hardcoded Google Maps API key was committed in `index.html`.
**Learning:** Static single-page applications served by simple web servers (like Nginx) cannot securely hold API keys in source control, nor can they read from a `.env` file natively at runtime. Environment injection must happen during container startup before the web server serves the static assets.
**Prevention:** Use an entrypoint script in the Docker container to replace placeholders in static files with environment variables before starting the server.
