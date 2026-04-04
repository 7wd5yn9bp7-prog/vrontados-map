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
## 2024-05-01 - DOM Query Optimization for State Management
**Learning:** Iterating over all elements of a class (e.g., `document.querySelectorAll('.place-card')`) to remove an 'active' state is inefficient, especially as the number of elements grows.
**Action:** Target only the elements that currently have the state (e.g., `document.querySelectorAll('.place-card.active')`) to minimize DOM operations and loop iterations.
