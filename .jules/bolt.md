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

## 2026-03-18 - DocumentFragment and O(1) DOM Queries
**Learning:** The application batches rendering of cards using `DocumentFragment`, preventing layout reflows and repaints in `renderPlaceCards` and `renderGalleryCards`. State management (`setActiveCard` and `fitAllMarkers`) utilizes O(1) queries like `document.querySelector('.class.active')` instead of O(N) traversals (`querySelectorAll('.class').forEach(...)`) to target and modify specific elements, substantially improving state toggling efficiency on dynamic DOMs.
**Action:** Consistently adopt `DocumentFragment` for batch DOM insertions and O(1) specific CSS selector queries for state modifications rather than traversing entire node lists.
