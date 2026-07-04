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
## 2026-07-04 - Optimize DOM queries and insertions
**Learning:** Multiple calls to `document.querySelectorAll()` when only one element is active or direct `appendChild` operations within loops trigger unnecessary reflows and performance overhead.
**Action:** Used `document.querySelector()` for targeted updates and `DocumentFragment` for batched DOM insertions to minimize reflows.
