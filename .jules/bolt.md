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
## 2026-06-03 - DOM Query Optimization
**Learning:** In UI state management, iterating over all elements with `querySelectorAll` to remove an 'active' class (O(N) operation) causes unnecessary layout thrashing.
**Action:** Replace `querySelectorAll` loops with targeted `querySelector('.active')` to efficiently update only the element that holds the active state (O(1) operation).
