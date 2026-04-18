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
## 2024-04-18 - Optimize DOM queries for state management
**Learning:** Iterating over all elements of a collection (e.g., all `.place-card` elements) just to clear an `active` state from one or two elements is an O(N) operation that scales poorly and causes unnecessary DOM reads.
**Action:** Use specific CSS selectors like `.class.active` to let the browser's optimized CSS engine find only the elements that need updating. Use `.querySelectorAll('.class.active').forEach(...)` to safely handle multiple active elements without throwing errors or causing UI regressions.
