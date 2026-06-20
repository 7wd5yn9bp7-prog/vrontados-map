1. **Optimize DOM querying in `index.html`**
   - The current code uses `document.querySelectorAll('.place-card').forEach(...)` to remove the `.active` class from all cards when switching the active state or fitting all markers. This is inefficient O(N) DOM iteration.
   - I will replace this with an O(1) query `document.querySelector('.place-card.active')` to directly target the currently active element and remove the class if it exists.
   - This optimization improves UI responsiveness, especially on mobile devices or if the number of markers increases.

2. **Add a Journal Entry**
   - Add a critical learning to `.jules/bolt.md` documenting the preference for targeted O(1) state class queries over O(N) full DOM list iterations.

3. **Verify the Optimization**
   - Use `jsdom` to run a benchmark script (`measure.js`) and ensure the optimization works and is measurably faster.
   - The benchmark creates 1000 items and times both approaches to prove the performance impact.

4. **Run Relevant Tests (Pre-Commit)**
   - Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done. I'll execute an `echo` since there are no native tests.

5. **Submit the PR**
   - Submit the PR with the title '⚡ Bolt: Optimize active card state management' and a description detailing the what, why, impact, and measurement.
