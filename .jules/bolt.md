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

## 2024-04-24 - Optimize DOM queries for active class removal
**Learning:** Iterating over all elements of a class to remove a state class (like `.active`) causes unnecessary DOM node traversals and JS operations. Querying `document.querySelectorAll('.class.active')` shifts the filtering to the browser's highly optimized CSS engine and minimizes the loop execution count. Using `querySelectorAll` rather than `querySelector` ensures UI safety in case multiple elements inadvertently acquire the active state.
**Action:** Always target the specific state class in the selector when cleaning up element states, e.g. `document.querySelectorAll('.item.active').forEach(...)`, rather than iterating over all items.
