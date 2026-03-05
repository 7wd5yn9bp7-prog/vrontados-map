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

## 2024-05-24 - DocumentFragment for batch DOM insertions
**Learning:** The application renders multiple elements (like place cards and gallery cards) dynamically. Directly appending each element to the DOM in a loop causes multiple layout reflows and repaints, which is a performance bottleneck for list rendering.
**Action:** Use `DocumentFragment` to batch DOM insertions outside the loop. This minimizes layout reflows and repaints, improving rendering performance from O(N) to O(1) DOM updates.
