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

## 2026-06-24 - Optimize DOM queries for mutually exclusive classes
**Learning:** Using `document.querySelectorAll('.class').forEach(...)` to clear an 'active' state from all elements before setting a new one is an O(N) operation. When only a single element can hold the class at a time, this iterates over many unchanged DOM nodes unnecessarily.
**Action:** Prefer direct, targeted O(1) DOM queries like `document.querySelector('.class.active')` to find and update only the specific element whose state needs changing.
