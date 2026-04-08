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
## 2024-04-08 - Optimize DOM Queries for State Management
**Learning:** To safely optimize DOM queries for state management (e.g., removing 'active' classes), use `document.querySelectorAll('.class.active').forEach(...)` instead of checking every element (e.g., `document.querySelectorAll('.class').forEach(...)`). This avoids iterating through all elements and prevents UI regressions if multiple elements accidentally acquire the active state.
**Action:** Always target specific active classes instead of generic classes when changing specific elements' class lists.
