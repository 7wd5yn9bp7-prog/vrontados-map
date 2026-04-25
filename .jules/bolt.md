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

## 2024-04-25 - DOM Query State Management Anti-Pattern
**Learning:** The codebase frequently uses an O(N) anti-pattern for state management by querying all elements of a class (e.g., `document.querySelectorAll('.place-card')`) and removing the 'active' class from every single one, causing unnecessary DOM interaction.
**Action:** Always optimize state removal queries by specifically targeting elements that currently hold the state (e.g., `.place-card.active`). Use `querySelectorAll('.class.active').forEach(...)` instead of `querySelector` to prevent UI regressions if multiple elements accidentally acquire the active state.
