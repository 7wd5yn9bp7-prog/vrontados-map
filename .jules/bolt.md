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

## 2026-04-19 - Efficient DOM Queries for State Management
**Learning:** Querying all elements of a class to remove an `active` state (e.g., `document.querySelectorAll('.class')`) is inefficient as it checks every element. However, using `document.querySelector('.class.active')` can cause UI regressions if multiple elements accidentally acquire the active state.
**Action:** Use `document.querySelectorAll('.class.active').forEach(...)` to safely and efficiently remove active classes without checking every element.
