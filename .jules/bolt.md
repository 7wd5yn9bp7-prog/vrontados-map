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

## 2026-07-05 - DOM batching and object property caching optimization
**Learning:** The application had suboptimal performance during rendering of place lists and gallery cards due to calculating distances on every render and using multiple appendChild DOM operations within a loop.
**Action:** Used DocumentFragment to batch DOM insertions to minimize layout thrashing, and cached the expensive distance calculation result inside the place object for subsequent reuse.
