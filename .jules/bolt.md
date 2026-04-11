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

## 2024-05-24 - DOM Query Optimization
**Learning:** In state management functions, querying all elements (e.g., `document.querySelectorAll('.class')`) to remove an 'active' state is inefficient, especially as the number of elements grows.
**Action:** Use targeted queries like `document.querySelectorAll('.class.active')` to only manipulate elements that currently have the state.
