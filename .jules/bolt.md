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

## 2024-04-14 - Optimize DOM Queries for State Management
**Learning:** Selecting all elements of a class (e.g. `.place-card`) to remove an `active` state triggers unnecessary DOM iterations.
**Action:** Use `.class.active` (e.g. `document.querySelectorAll('.place-card.active')`) to directly target only the elements needing state removal, improving efficiency without risking regressions from removing `active` on unrelated components.
