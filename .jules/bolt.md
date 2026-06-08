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
## 2024-05-24 - Optimize O(N) DOM queries for state lookup

**Learning:** When managing UI state like removing an "active" class across a large list of elements (e.g., place cards), `document.querySelectorAll('.class').forEach(...)` performs an O(N) operation evaluating every matching element in the DOM. In this app, only one element is ever active at a time, making this full traversal a significant and unnecessary bottleneck.
**Action:** Replace `document.querySelectorAll('.active').forEach(...)` with `document.querySelector('.active')` followed by a null check and class removal. This reduces the state cleanup to an O(1) operation by finding and updating only the specific element that holds the active state.
