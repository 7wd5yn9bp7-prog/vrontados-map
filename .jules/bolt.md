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

## 2024-05-24 - Optimize active state toggling queries
**Learning:** In applications rendering lists of dynamic items (like place cards), resetting active states using `document.querySelectorAll('.item').forEach(...)` creates unnecessary O(N) DOM iterations.
**Action:** Always prefer O(1) queries like `document.querySelector('.item.active')` to pinpoint and remove the state from the specific active element directly.
