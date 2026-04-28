## 2024-05-24 - [Fix DOM-based XSS in InfoWindow and place cards]
**Vulnerability:** Insecure use of innerHTML to inject dynamic place data into map InfoWindow components and UI cards.
**Learning:** Even if data is currently hardcoded, third-party libraries (like Google Maps) that accept HTML strings in configurations (e.g., content) are a prime vector for DOM-based XSS when scaling to dynamic APIs.
**Prevention:** Always use document.createElement and textContent instead of template literals and innerHTML for DOM construction.
