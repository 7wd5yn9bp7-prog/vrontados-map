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

## 2024-05-01 - DOM Query Optimization for State Classes
**Learning:** The codebase previously updated state by querying all elements of a type (e.g., `document.querySelectorAll('.place-card')`) before modifying classes, which caused unnecessary operations on elements that didn't need changes.
**Action:** When clearing state classes like `active`, query only the targeted elements (e.g., `document.querySelectorAll('.place-card.active')`) to safely reduce DOM operations while ensuring UI regressions don't occur if multiple elements are active.
