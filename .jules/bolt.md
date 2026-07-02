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

## 2026-07-02 - Optimize DOM iterations in map interaction
**Learning:** In interactive map applications where UI elements (info windows, active cards) change state synchronously with user interaction, iterating over all elements with \`querySelectorAll\` and \`forEach\` to find the active state causes unnecessary O(n) operations on every click.
**Action:** Store the currently active element index (e.g., \`activeMarkerIndex\`) to explicitly toggle only the previously active and newly active elements in O(1) time.
