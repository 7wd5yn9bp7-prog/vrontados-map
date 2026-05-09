## 2024-05-09 - Fix XSS Vulnerability in DOM Rendering
**Vulnerability:** The application was using `innerHTML` extensively to render complex DOM structures (like InfoWindows and cards) from data objects.
**Learning:** While the data here is static, relying on `innerHTML` for dynamic content insertion is a significant cross-site scripting (XSS) risk if the data source ever changes or includes user input. It also makes the code harder to secure.
**Prevention:** Always use secure DOM manipulation methods like `document.createElement`, `textContent`, and programmatic event listeners (`onclick = () => {}`) instead of `innerHTML` when building UI elements.
