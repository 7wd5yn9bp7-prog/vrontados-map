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
## 2024-12-08 - Optimize UI State Lookup
**Learning:** In frontend performance, clearing "active" classes on UI elements using `document.querySelectorAll('.item').forEach(...)` creates an O(N) operation that iterates over all items. For lists (like places on a map), this operation scales poorly and forces unnecessary browser repaints/style recalculations for unchanged elements.
**Action:** Replace O(N) global iterations with O(1) targeted lookups using `document.querySelector('.item.active')`. This immediately isolates the single element that needs modification and scales perfectly regardless of the list size.
