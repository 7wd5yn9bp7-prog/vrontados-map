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
## 2026-07-03 - Batching DOM Updates
**Learning:** Inside `index.html`, appending elements directly inside a `forEach` loop triggers multiple DOM reflows and repaints, creating a performance bottleneck for rendering dynamic lists.
**Action:** Used `DocumentFragment` to batch DOM element insertions before appending them to the actual document container to minimize reflows and repaints.
