## 2026-03-24 - Missing Security Headers in Nginx
**Vulnerability:** The application was served without essential HTTP security headers (X-Frame-Options, X-Content-Type-Options, X-XSS-Protection, Referrer-Policy, CSP), leaving it vulnerable to Clickjacking, MIME-type sniffing, and XSS.
**Learning:** The default Nginx configuration does not include these headers automatically. When deploying static sites or single-page applications via Nginx, these must be explicitly added to the `server` block.
**Prevention:** Always include a baseline set of security headers in Nginx configuration templates for new deployments.
