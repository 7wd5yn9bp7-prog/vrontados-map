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

## 2026-06-17 - Optimize UI state management DOM queries
**Learning:** When optimizing UI state management (such as removing 'active' classes from elements), replacing O(N) full DOM iterations (like `querySelectorAll('.class').forEach(...)`) with targeted O(1) DOM queries (like `document.querySelector('.active')`) significantly improves efficiency, especially in lists that grow over time.
**Action:** Always prefer direct `querySelector` for removing state classes from previously active single elements instead of iterating over all possible target elements.
