
## 2024-04-25 - Third-Party Configuration XSS
**Vulnerability:** Insecure innerHTML usage extending into third-party library configurations (Google Maps InfoWindow).
**Learning:** It's easy to overlook XSS vulnerabilities when they are embedded within a third-party configuration object rather than direct DOM node manipulations.
**Prevention:** Comprehensively review the entire file for all instances of vulnerability, including secondary contexts like external library objects.
