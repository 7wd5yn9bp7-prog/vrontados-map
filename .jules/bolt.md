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

## 2024-05-18 - DocumentFragment for batch DOM insertions in index.html
**Learning:** The application's `renderPlaceCards` and `renderGalleryCards` functions iterate over landmark data and append elements directly to the DOM one by one inside the loop. This causes unnecessary layout reflows and repaints, which is a performance bottleneck for list rendering in this architecture.
**Action:** Use `DocumentFragment` (`document.createDocumentFragment()`) to batch DOM insertions within loops, appending the fragment to the container only once after the loop finishes.
