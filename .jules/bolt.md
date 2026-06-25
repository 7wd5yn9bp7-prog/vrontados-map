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

## 2026-06-25 - DOM Query Optimization
**Learning:** When managing UI states like an 'active' class, iterating over the entire node list with `querySelectorAll('.class').forEach(...)` introduces an inefficient O(N) operation.
**Action:** Always prefer direct, targeted O(1) DOM queries like `document.querySelector('.class.active')` to fetch and update only the necessary elements, avoiding redundant loop iterations.
