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

## 2026-06-23 - Optimized active state DOM queries
**Learning:** Using `querySelectorAll` and iterating through all items to remove an `active` class scales linearly (O(n)) with the number of items and involves unnecessary DOM access.
**Action:** Use `querySelector('.active')` to target only the currently active element (O(1) equivalent) before applying state changes.
