# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY

## 2024-10-24 - DocumentFragment Batching
**Learning:** The application renders lists of places and gallery cards by dynamically constructing elements inside a `forEach` loop and immediately appending them to the container (e.g., `container.appendChild(card);`). This causes a separate layout reflow and repaint for each card. Using `DocumentFragment` is highly effective here since the data array is relatively small and can be batched entirely off-DOM before appending, which only triggers a single reflow.
**Action:** When dynamically generating multiple sibling elements in a loop, always default to constructing them within a `DocumentFragment` and attaching the fragment to the DOM once after the loop, to maximize performance.
