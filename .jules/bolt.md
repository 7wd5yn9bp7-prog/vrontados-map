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

## 2026-04-30 - Optimize DOM queries for state management
**Learning:** Checking every element with a common class (e.g., `document.querySelectorAll('.class').forEach(...)`) to remove a state class like 'active' is inefficient.
**Action:** Use a more specific selector (e.g., `document.querySelectorAll('.class.active').forEach(...)`) to target only the elements that actually need the state removed. This safely avoids iterating over all unaffected elements while preventing UI regressions if multiple elements accidentally acquire the active state.
