## 2026-07-07 - Hardcoded API Key
**Vulnerability:** Hardcoded Google Maps API key found in index.html.
**Learning:** Hardcoding secrets like API keys directly into source control makes them permanent and easily extractable. Even if intended for frontend use, keys should be injected at runtime/build time to separate configuration from code and allow rotation without code changes.
**Prevention:** Use environment variables injected at deployment time (e.g., via Docker entrypoint) and ensure API keys are strictly domain/HTTP referer restricted.
