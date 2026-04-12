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
## 2024-05-15 - Optimize DOM Query for Active Classes
**Learning:** Selecting all elements of a class to remove an 'active' state is inefficient, but `document.querySelector('.class.active')` can cause regressions if multiple elements accidentally have the state.
**Action:** Use `document.querySelectorAll('.class.active').forEach(...)` to safely optimize removing the active state while preventing regressions.
