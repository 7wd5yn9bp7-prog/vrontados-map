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
## 2024-04-09 - Optimize DOM Queries for State Management
**Learning:** Querying all elements to remove an 'active' class (e.g., `.place-card`) scales poorly as the DOM grows, causing unnecessary DOM operations.
**Action:** Safely optimize by querying only elements with the active class (e.g., `.place-card.active`), using `.forEach(...)` instead of a single element selector to prevent UI regressions if multiple elements acquire the state.
