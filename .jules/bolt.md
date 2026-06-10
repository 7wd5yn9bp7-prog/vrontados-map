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

## 2026-06-10 - [Optimize DOM Node Iteration for Active State Management]
**Learning:** In frontend applications that toggle a single "active" state among many sibling elements, using `document.querySelectorAll` to iterate over every node just to remove an 'active' class from potentially one element is an O(N) operation that scales poorly with the number of nodes.
**Action:** When optimizing UI state management (such as removing 'active' classes from elements), prefer direct, targeted DOM queries (e.g., `document.querySelector('.active')`) over introducing fragile external index tracking variables, which can lead to visual desynchronization bugs if the state becomes out of sync.
