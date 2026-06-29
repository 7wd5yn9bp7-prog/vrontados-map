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

## 2026-06-29 - DOM Optimization: State Queries
**Learning:** When managing UI state (e.g., clearing 'active' classes), iterating over all elements using O(N) `document.querySelectorAll('.class').forEach(...)` is inefficient and causes unnecessary DOM reads.
**Action:** Always prefer direct, targeted O(1) queries using `document.querySelector('.class.active')?.classList.remove('active')` to surgically update only the element that needs changing.
