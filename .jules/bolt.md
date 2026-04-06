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

## 2024-04-06 - Optimize class removal with targeted DOM queries
**Learning:** Iterating over all elements of a class (e.g., `.place-card`) just to remove a state class (`active`) is inefficient, especially as the list grows. It causes unnecessary operations.
**Action:** Target only the elements that currently hold the state by chaining selectors (e.g., `document.querySelectorAll('.place-card.active')`). This prevents UI regressions by ensuring any stray active elements are cleaned up while significantly reducing loop iterations.
