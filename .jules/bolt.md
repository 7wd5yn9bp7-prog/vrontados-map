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

## 2024-03-24 - O(1) DOM Queries for State Management
**Learning:** For mutually exclusive state management (like an "active" class on a list of items), using an $O(N)$ DOM query and traversal like `document.querySelectorAll('.class').forEach(...)` to reset the state is inefficient. It iterates over every single item just to find and update the one active item.
**Action:** Use an $O(1)$ query like `document.querySelector('.class.active')` to directly target and update only the specific element that currently has the state, significantly reducing unnecessary DOM operations.
