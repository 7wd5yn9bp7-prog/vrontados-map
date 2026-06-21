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

## 2026-06-21 - Optimize active class removal
**Learning:** When managing UI states like 'active' classes, iterating over all possible elements (O(N) operations using querySelectorAll) is inefficient.
**Action:** Always prefer direct, targeted O(1) DOM queries (like querySelector('.active')) to find and update only the element that currently holds the state.
