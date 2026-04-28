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
## 2026-04-28 - Optimize state class removal

**Learning:** Iterating over all matching elements (e.g., `.place-card`) just to remove an 'active' state class causes unnecessary DOM interactions.
**Action:** Append the state class to the query selector (e.g., `.place-card.active`) to target and process only the elements that actually need updating.
