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
## 2026-05-31 - O(1) DOM Queries
**Learning:** Avoid `O(N)` queries like `document.querySelectorAll('.class').forEach(...)` when the previous state is known and an `O(1)` query using `document.getElementById` can target the exact previously active element.
**Action:** Track previous state variables (like `activeMarkerIndex`) to optimize class removal toggles rather than querying the entire DOM.
