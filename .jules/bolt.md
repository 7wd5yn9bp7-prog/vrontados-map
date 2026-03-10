# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY

This journal is for recording critical performance learnings.
Only add entries for:
- A performance bottleneck specific to this codebase's architecture
- An optimization that surprisingly DIDN'T work (and why)
- A rejected change with a valuable lesson
- A codebase-specific performance pattern or anti-pattern
- A surprising edge case in how this app handles performance

Format: `## YYYY-MM-DD - [Title]
**Learning:** [Insight]
**Action:** [How to apply next time]`

## 2024-05-18 - DocumentFragment for DOM Insertions
**Learning:** The application uses pure vanilla JavaScript and initially rendered lists (`renderGalleryCards`, `renderPlaceCards`) by appending elements one by one inside a `forEach` loop. This causes O(N) layout reflows and repaints.
**Action:** Use `document.createDocumentFragment()` to batch DOM insertions in vanilla JS rendering loops, reducing reflows to O(1).
