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
## 2024-05-24 - DOM Query Optimization for State Management
**Learning:** Querying `document.querySelectorAll('.class')` and iterating through all matching elements to remove an active state causes unnecessary browser rendering checks and layout trashing, especially as the DOM grows. Querying specifically for the active state (`.class.active`) is significantly faster.
**Action:** Always append state modifiers to selectors (e.g., `.place-card.active`) when clearing states globally, rather than iterating over all baseline elements. Use `querySelectorAll` over `querySelector` to prevent UI regressions if multiple elements accidentally acquire the active state.
