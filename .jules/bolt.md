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
## 2026-07-01 - Optimize DOM insertions with DocumentFragment
**Learning:** Frequent DOM insertions in loops (like appending elements directly to a container in a `forEach` loop) cause multiple reflows and repaints, which can degrade performance, especially on mobile devices or with many items.
**Action:** Always batch DOM insertions using `document.createDocumentFragment()` when adding multiple elements at once. Append all elements to the fragment first, and then append the fragment to the DOM in a single operation.
