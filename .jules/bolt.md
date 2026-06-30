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

## 2026-06-30 - DOM Iteration Optimization
**Learning:** Frequent UI interactions (like clicking markers) that iterate over all `.place-card` elements with `querySelectorAll(...).forEach` to update state cause unnecessary layout thrashing and CPU overhead.
**Action:** When updating exclusive UI states (like 'active' classes), target the specific active element directly using `.querySelector('.active')` to turn O(N) DOM operations into O(1).
