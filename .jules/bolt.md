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

## 2026-06-13 - Optimize UI State Management
**Learning:** O(N) DOM queries (like `querySelectorAll('.class').forEach(...)`) to clear active states in lists are inefficient when only one element is active at a time. This represents a linear time complexity operation for what should be constant time.
**Action:** Replace `querySelectorAll('.class').forEach` with `document.querySelector('.class.active')` to achieve an O(1) state lookup, which avoids unnecessary iterations over the entire collection of DOM nodes.
