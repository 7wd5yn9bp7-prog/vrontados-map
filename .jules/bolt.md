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

## 2024-05-24 - DOM Query Optimization for State Management
**Learning:** Iterating over all elements of a certain class to remove an active state is an O(n) operation that can be costly on large lists. Selecting only the active elements (`.class.active`) is faster, but we must still use `querySelectorAll` and iterate over the results instead of `querySelector` to prevent UI regressions if multiple elements accidentally acquire the active state.
**Action:** Always use `document.querySelectorAll('.class.active').forEach(...)` instead of generic class selectors or `querySelector` when resetting state classes.
