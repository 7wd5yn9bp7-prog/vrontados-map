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
## 2024-03-27 - Optimize DOM state queries
**Learning:** When clearing an active state from a list of items (like `.place-card`), selecting all items to remove the class is inefficient.
**Action:** Use `.class.active` selector to only target and update elements that currently have the state.
