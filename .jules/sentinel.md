## 2024-04-26 - Insecure innerHTML rendering

**Vulnerability:** DOM-based Cross-Site Scripting (XSS) vulnerability via multiple `innerHTML` assignments injecting unescaped properties into the DOM and third-party API configurations.
**Learning:** Using `innerHTML` for dynamic templates creates inherent risk, even with static data, as changing the source to an external API introduces immediate XSS. Inline HTML handlers complicate this refactoring.
**Prevention:** Always use `document.createElement()` and `textContent` for constructing dynamic elements. Comprehensively convert all contexts, including library configurations, and use programmatic listeners.
