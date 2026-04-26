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
## 2024-05-18 - Optimized active class removal from DOM elements
**Learning:** Selecting only elements with `.place-card.active` significantly reduces loop overhead compared to checking all `.place-card` elements and calling `classList.remove('active')` indiscriminately.
**Action:** When removing state classes, always optimize queries to explicitly target only the elements possessing that state to avoid unnecessary DOM traversals.
