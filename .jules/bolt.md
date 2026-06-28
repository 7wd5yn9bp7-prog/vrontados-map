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

## 2026-06-28 - Targeted O(1) DOM Queries vs O(N) Iterations
**Learning:** When managing active states in lists or card components (like removing an 'active' class), using `document.querySelectorAll('.class').forEach(...)` iterates over every element (O(N)), which scales poorly as the list grows.
**Action:** Always prefer a targeted O(1) query like `document.querySelector('.class.active')` to find and modify only the currently active element.
