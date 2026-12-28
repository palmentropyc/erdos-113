# Erdős Problem #113 — Bipartite Graphs of Treewidth at Most 2

Erdős Problem #113 asked whether a bipartite graph $H$ satisfies $\mathrm{ex}(n, H) = O_H(n^{3/2})$ if and only if $H$ is $2$-degenerate. Both directions are already disproved in general (Janzer 2021/2023; OpenAI 2026).

This folder gives a self-contained, hand-proved partial result establishing sharp all-$n$ Turán upper bounds for a broad classic class of $2$-degenerate bipartite graphs:
- **Theorem 1:** Every bipartite graph $H$ on $v \ge 1$ vertices of treewidth at most $2$ (equivalently, series-parallel / $K_4$-minor-free) satisfies $\mathrm{ex}(n, H) \le \sqrt{5v}\,n^{3/2}$ for all $n \ge 1$ (sharp in $\sqrt{v}$ via $K_{2,v-2}$).
- **Corollary 1.1:** Every bipartite outerplanar graph on $v \ge 1$ vertices satisfies $\mathrm{ex}(n, H) \le \sqrt{3v}\,n^{3/2}$ for all $n \ge 1$.
- **Theorem 2:** Unified bound $\mathrm{ex}(n, H) \le \sqrt{(2k+1)v}\,n^{3/2}$ for all $(2, k)$-codegree-constructible bipartite graphs (also covering Füredi's $U^+(s,2,t)$).
- **Theorem 3:** An explicit $60$-vertex $2$-connected planar bipartite series-parallel graph $G_{\mathrm{2c}}$ that is not a subgraph of any $2$-star-flip graph, tree-degenerate graph ($r \le 2$), complexity-$\le 2$ graph, chordal bipartite graph, or one-side all-but-one degree-$\le 2$ graph.

## Files and Reproduction
- `PROOF.md`: complete hand proofs and literature references.
- `body.md`: submission summary (< 6000 characters).
- `verify_primary.py`, `verify_independent.py`: two independent verification scripts (pure stdlib + NetworkX/NumPy).
- `run_all.sh`: runs both verifiers (under 5 seconds), saves logs to `logs/`, and exits non-zero on failure.

## Use of AI
This proof and accompanying verification code were developed and written by Google Gemini in Antigravity at Daniel Seijo's request, verified with two independent Python scripts, and have not been reviewed by a human mathematician.
