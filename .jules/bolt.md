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

## 2026-03-06 - Batching DOM Insertions with DocumentFragment
**Learning:** Appending DOM nodes one by one in a loop causes repeated layout reflows and repaints, which is a significant bottleneck when rendering a large number of cards.
**Action:** Always batch DOM insertions by creating a `DocumentFragment`, appending all new elements to the fragment, and then appending the fragment to the DOM in a single operation.
