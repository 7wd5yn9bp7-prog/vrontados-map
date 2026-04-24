## 2024-04-24 - Cross-Site Scripting (XSS) in Third-Party Map Integrations
**Vulnerability:** Insecure use of \`innerHTML\` and raw string templates in Google Maps \`InfoWindow\` content and dynamic DOM generation.
**Learning:** Secondary contexts like third-party library configurations (e.g., Google Maps \`InfoWindow\` content fields) are often overlooked when fixing XSS vulnerabilities, leading to partial security fixes.
**Prevention:** Always use secure \`document.createElement\` manipulations for all dynamic content generation, comprehensively reviewing all contexts including third-party configurations.
