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
## 2024-04-15 - DOM State Management Optimization
**Learning:** In vanilla JS architectures, UI state is managed via class toggling. Unbounded DOM queries (`document.querySelectorAll('.place-card')`) create unnecessary O(N) iterations during every state update.
**Action:** Always scope DOM queries for state removal strictly to the active subset (`.class.active`). Use `querySelectorAll` instead of `querySelector` to prevent UI state desync regressions if multiple elements accidentally acquire the active state.
