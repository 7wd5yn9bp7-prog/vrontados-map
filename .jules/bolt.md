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

## 2024-05-27 - DocumentFragment for DOM Batching
**Learning:** In static HTML/JS architectures like this one, sequentially appending multiple complex elements directly to the DOM within a loop (e.g., in `renderPlaceCards` and `renderGalleryCards`) triggers multiple layout reflows and repaints, severely degrading rendering performance.
**Action:** Always use `DocumentFragment` to batch DOM insertions. Append elements to the fragment in the loop, then append the fragment to the DOM once outside the loop. This minimizes layout thrashing.
