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

## 2024-05-15 - DOM Batching with DocumentFragment
**Learning:** Found a performance bottleneck where iterating over a dataset and calling `container.appendChild(card)` directly inside the loop caused multiple synchronous DOM reflows and repaints (O(n) insertions).
**Action:** When generating multiple DOM elements dynamically via loop in vanilla JavaScript, always create a `DocumentFragment` first, append the new elements to the fragment inside the loop, and finally append the entire fragment to the DOM container. This batches the insertions into a single operation (O(1)), significantly reducing render time.
