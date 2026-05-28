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
## 2026-05-28 - Optimize DOM queries for active states
**Learning:** Using `querySelectorAll` to reset UI states across all elements (like removing an 'active' class from all cards) is an O(n) operation that forces unnecessary style recalculations.
**Action:** Always utilize state variables (like `activeIndex`) to directly target and update only the previously active element in O(1) time.
