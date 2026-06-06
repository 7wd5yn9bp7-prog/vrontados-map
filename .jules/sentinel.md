## 2026-06-06 - Remove Hardcoded API Key
**Vulnerability:** Hardcoded Google Maps API key in index.html.
**Learning:** Hardcoding secrets like API keys in source code exposes them in version control. Even for frontend keys that are eventually exposed to the client, keeping them out of version control prevents unauthorized use if the repository is public or accessed by unauthorized individuals.
**Prevention:** Use environment variables and inject them at runtime using Docker entrypoints or server-side rendering.
