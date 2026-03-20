## 2024-05-20 - Prevent DOM-based XSS in Dynamic Rendering

**Vulnerability:** The application was dynamically rendering place names and descriptions into the DOM using `innerHTML` without prior sanitization or escaping. If the data source (`places`) was externally controlled, it would allow a DOM-based Cross-Site Scripting (XSS) attack.
**Learning:** Using `innerHTML` with unsanitized data, even if currently sourced locally, is a severe security risk and bad practice. As applications evolve and static data is replaced with API calls, these hidden vectors become exploitable. Additionally, inserting unsanitized strings into HTML attributes (like `aria-label`) using template literals can break the DOM markup.
**Prevention:** Always sanitize or escape dynamic data before inserting it into the DOM. Use a utility function to encode special characters (`<`, `>`, `&`, `"`, `'`) into their corresponding HTML entities, or use `textContent`/`innerText` where HTML formatting is not required.
