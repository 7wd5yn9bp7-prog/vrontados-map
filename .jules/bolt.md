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

## 2024-05-15 - [Batch DOM operations and static precalculations]
**Learning:** In a static site with multiple instances of UI components rendering simultaneously (like `renderPlaceCards` and `renderGalleryCards`), iteratively calculating data based on static variables and rendering directly to the DOM triggers unnecessary CPU load and successive layout reflows/repaints.
**Action:** When working on rendering loops over static data, use a `DocumentFragment` to batch DOM appends before rendering to the main container, and precalculate dependent properties beforehand to lower CPU workload during rendering.
