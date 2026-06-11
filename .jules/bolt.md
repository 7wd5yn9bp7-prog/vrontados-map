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
## 2026-06-11 - Optimize DOM Query for Active Class Removal
**Learning:** Found multiple instances where `.forEach()` was used to iterate over all `.place-card` elements to remove the 'active' class, resulting in an O(N) DOM operation.
**Action:** Replace `document.querySelectorAll('.place-card').forEach(...)` with `document.querySelector('.place-card.active')` which returns only the active element in O(1) time and is vastly more efficient, particularly as the number of elements scales.
