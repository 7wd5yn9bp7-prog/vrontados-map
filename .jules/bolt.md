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

## 2026-03-29 - O(1) DOM Queries for State Management
**Learning:** This application previously used O(N) DOM traversals (\`document.querySelectorAll('.class').forEach(...)\`) to clear active states across place cards. This is an anti-pattern that introduces unnecessary overhead as the number of elements grows.
**Action:** Always target specific active elements using O(1) queries like \`document.querySelector('.class.active')\` when toggling states, and carefully scope newly introduced variables to avoid redeclaration conflicts.
