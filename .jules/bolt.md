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

## 2026-06-01 - O(1) state lookup vs O(N) DOM queries
**Learning:** Using `document.querySelectorAll` to remove classes in frequently triggered events causes layout thrashing/reflows and is an O(N) operation.
**Action:** Use an O(1) state lookup (like storing the active element index) to directly target the exact element needing updates, bypassing full DOM traversals. Also, use `DocumentFragment` for batching DOM insertions to reduce reflows.
