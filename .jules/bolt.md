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

## 2026-05-27 - Optimize DOM queries for state management
**Learning:** Querying all elements with a generic class (e.g., `.place-card`) and iterating to remove state classes like `.active` forces unnecessary NodeList iteration. This is particularly inefficient for larger lists.
**Action:** Use more specific CSS selectors (e.g., `.place-card.active`) in `document.querySelectorAll` to explicitly target and mutate only the elements that currently hold the state class, avoiding redundant DOM operations.
