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

## 2024-04-02 - Optimize DOM queries for state management
**Learning:** Querying `document.querySelectorAll('.class')` to clear state classes iterates over all elements needlessly. Querying `document.querySelectorAll('.class.active')` is faster while safely avoiding UI regressions if multiple elements accidentally acquire the active state.
**Action:** Always scope `querySelectorAll` specifically to the state class being removed.
