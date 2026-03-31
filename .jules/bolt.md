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

## 2024-03-31 - [Optimize DOM query for state management]
**Learning:** Using `document.querySelectorAll('.class').forEach(...)` to target and toggle active states traverses all elements and is O(N), which degrades performance.
**Action:** Use an O(1) query like `document.querySelector('.class.active')` to target and update only the specific active element, optimizing the DOM query.

## 2024-03-31 - [Optimize DOM query to prevent regression]
**Learning:** Using `document.querySelector('.class.active')` might cause regressions if the UI accidentally applies the active class to multiple elements.
**Action:** Use `document.querySelectorAll('.class.active').forEach(...)` to safely target and update all active elements while still optimizing the DOM query to avoid checking every element.
