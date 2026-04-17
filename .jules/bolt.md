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

## 2024-05-18 - Target Specific State Classes in DOM Queries
**Learning:** When managing UI state like 'active' classes across a list of elements (e.g., `.place-card`), blindly iterating over all elements with `document.querySelectorAll('.place-card')` to remove the class is inefficient, especially as the list grows.
**Action:** Optimize DOM queries to only target elements that actually have the state class using `document.querySelectorAll('.place-card.active')`. This minimizes the NodeList size and loop iterations. Always prefer targeted attribute/class queries over blanket iterations when resetting UI states.
