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
## 2026-05-30 - Pre-calculate values and batch DOM operations
**Learning:** Redundant calculations (like Haversine distance) inside loops during rendering and individual DOM insertions (`appendChild`) cause performance bottlenecks through multiple reflows and repaints.
**Action:** Use a `DocumentFragment` to batch DOM append operations and pre-calculate invariant data before rendering loops to improve performance.
