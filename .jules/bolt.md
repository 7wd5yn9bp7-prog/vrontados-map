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
## 2026-06-14 - DOM Query Optimization for Active State
**Learning:** Using `querySelectorAll('.class').forEach(...)` to remove an 'active' class iterates over the entire NodeList (O(N)), which scales poorly as the number of elements grows.
**Action:** Replace full DOM iterations with a targeted O(1) query like `document.querySelector('.class.active')` to directly select and update only the element that needs changing.
