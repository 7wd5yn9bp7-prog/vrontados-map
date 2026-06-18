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

## 2026-06-18 - Optimize DOM state queries from O(N) to O(1)
**Learning:** In state management functions that toggle active classes, using `querySelectorAll('.class').forEach(...)` iterates over all elements unnecessarily. Using `querySelector('.class.active')` makes this an O(1) operation by targeting only the element that needs changing.
**Action:** When updating active states in lists or collections, prefer targeted O(1) queries over O(N) full iterations to improve performance.
