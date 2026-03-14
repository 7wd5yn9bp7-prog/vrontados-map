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

## 2025-03-14 - Batch DOM Insertions with DocumentFragment
**Learning:** In a static HTML application lacking modern framework rendering optimizations, dynamically appending multiple elements sequentially (like `place-cards` or `gallery-cards` inside a loop) causes continuous layout reflows/repaints that degrade page load and interaction performance.
**Action:** Always batch DOM insertions in native JS using `document.createDocumentFragment()` before appending the final fragment to the target container to minimize browser reflows and layout thrashing.
