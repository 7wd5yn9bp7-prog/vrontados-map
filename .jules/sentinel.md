## 2026-06-10 - Remove Hardcoded API Key in Static Frontend

**Vulnerability:** A hardcoded Google Maps API key was found directly inside the static `index.html` frontend.
**Learning:** Static frontend apps (e.g. served via Nginx) lack a backend server to render environment variables into HTML on the fly. Hardcoding secrets directly into source code is insecure and poses severe risks.
**Prevention:** For static apps, use a Docker entrypoint script with `sed` to inject environment variables (like API keys) into placeholders in the HTML files immediately prior to the Nginx startup.
