## 2026-06-25 - Hardcoded Google Maps API Key
**Vulnerability:** A hardcoded Google Maps API key was found in the frontend `index.html` file, exposing it to potential abuse and quota exhaustion.
**Learning:** External API keys are often directly embedded in client-side code during rapid prototyping or tutorials, bypassing secure configuration practices.
**Prevention:** Always inject API keys via environment variables during the build process or fetch them securely from a backend service, ensuring they are not committed to source control.
