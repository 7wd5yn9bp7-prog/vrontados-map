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

## 2024-06-22 - Optimize DOM class removal
**Learning:** When removing an 'active' class from a list of elements, iterating over all elements with `querySelectorAll` is O(n) and causes unnecessary DOM reads. We can target just the active element directly.
**Action:** Prefer direct O(1) DOM queries like `document.querySelector('.active')` over inefficient O(n) full DOM iterations when updating single active states.
