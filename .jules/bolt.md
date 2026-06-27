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
## 2026-06-27 - Optimize DOM queries for UI state management
**Learning:** Using `querySelectorAll('.class').forEach(...)` to reset UI state is an O(N) operation and inefficient when only one element is expected to have the class.
**Action:** Prefer direct, targeted O(1) DOM queries like `document.querySelector('.active')` to optimize UI state management.
