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

## 2024-05-24 - O(N) DOM Traversal Anti-Pattern for State Management
**Learning:** Found an anti-pattern in Vrontados map where state management (toggling active states on map cards) was done by traversing all elements (`document.querySelectorAll('.class').forEach(...)`) instead of targeting the specific active element. This causes unnecessary O(N) DOM queries on every state change.
**Action:** Replace O(N) DOM queries with targeted O(1) queries (`document.querySelector('.class.active')`) to directly access and modify the specific element whose state needs updating, improving performance.
