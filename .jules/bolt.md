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

## 2026-04-16 - Optimize DOM queries for removing classes
**Learning:** In state management functions that clear an 'active' state from a list of elements (like place cards), querying all elements (e.g., `document.querySelectorAll('.class')`) and removing the class from each one is inefficient.
**Action:** Always optimize DOM queries by selecting only the elements that currently have the state (e.g., `document.querySelectorAll('.class.active')`). This reduces the number of elements processed and avoids unnecessary DOM manipulations.
