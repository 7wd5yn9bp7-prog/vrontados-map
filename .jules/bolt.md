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

## 2024-04-20 - Optimize DOM Queries for State Management
**Learning:** Iterating over all elements with a class to remove an "active" state is inefficient (O(n) DOM operations). Querying for the specific intersection of the class and the "active" state (e.g., `.class.active`) reduces the operations to O(1) or O(few), significantly improving performance when lists grow large.
**Action:** Always use `.class.active` (or equivalent) in `querySelectorAll` when removing state classes instead of iterating over the entire list of elements.
