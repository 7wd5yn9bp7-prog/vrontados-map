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

## 2024-04-03 - Optimize DOM State Queries
**Learning:** When clearing an active state from a list of elements, querying all elements (e.g., `.place-card`) scales linearly with the number of items. Using a targeted selector like `.place-card.active` significantly reduces the NodeList size, preventing unnecessary iterations.
**Action:** Always use `.class.active` (or similar targeted selectors) instead of `.class` when removing state classes to optimize DOM queries, especially in functions called frequently.
