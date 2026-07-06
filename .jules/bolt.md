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
## 2026-07-06 - Optimize List Rendering with DocumentFragment
**Learning:** Repeatedly appending elements directly to the DOM within a loop (e.g., `container.appendChild(card)`) causes continuous layout thrashing, recalculations, and repaints in the browser.
**Action:** Use a `DocumentFragment` to batch DOM insertions. Append elements to the fragment during the loop, and then append the fragment to the container once at the end. This guarantees only a single reflow/repaint, which is critical for rendering performance in lists.
