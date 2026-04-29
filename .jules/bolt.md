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

## 2024-04-29 - Safe DOM query optimization for state management
**Learning:** When removing state classes (like 'active'), `document.querySelectorAll('.place-card').forEach(...)` unnecessarily checks every element, causing O(N) operations.
**Action:** Use `document.querySelectorAll('.place-card.active').forEach(...)` to target only the elements needing updates. This optimizes the query safely without risking UI regressions that might occur with a single `querySelector('.place-card.active')` if multiple elements accidentally acquired the state.
