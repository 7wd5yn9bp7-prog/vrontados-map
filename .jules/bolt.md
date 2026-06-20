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
## 2026-06-20 - DOM Iteration vs Targeted Queries
**Learning:** In frontend performance, when toggling state classes (like 'active'), repeatedly running `querySelectorAll('.class').forEach(...)` creates unnecessary O(N) DOM iterations that scale poorly as the number of elements grows.
**Action:** Always prefer targeted O(1) queries like `document.querySelector('.class.active')` to pinpoint the specific element holding the state instead of iterating through the entire collection.
