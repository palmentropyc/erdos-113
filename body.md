**Note:** Erdős #113 is already disproved in both directions (Janzer 2021/2023; OpenAI 2026). We prove sharp all-$n$, optimal-$\sqrt{v}$ Turán upper bounds for all bipartite graphs of treewidth $\le 2$ (series-parallel / $K_4$-minor-free) and all $(2, k)$-codegree-constructible bipartite graphs, plus an explicit $60$-vertex $2$-connected planar separation graph outside all previously known $O(n^{3/2})$ classes.

## Statement

Erdős Problem #113 (Erdős–Simonovits) asked whether, for every bipartite graph $H$, $\mathrm{ex}(n, H) = O_H(n^{3/2})$ holds if and only if $H$ is $2$-degenerate. Here $\mathrm{ex}(n, H)$ is the maximum number of edges in an $n$-vertex simple graph containing no copy of $H$.

## Known

- **Disproofs of #113:** Janzer (`arXiv:2109.06110`) gave $3$-regular bipartite graphs with $\mathrm{ex}(n, H) = O_H(n^{4/3+\varepsilon})$ ("only if"); OpenAI (`ten-proofs-oai.pdf`, Ch. 10 Thm. 1.2) gave a $2$-degenerate bipartite graph with $\mathrm{ex}(n, H) \ge c n^{3/2+\varepsilon}$ ("if" / #146, $r=2$).
- **Known $O(n^{3/2})$ $2$-degenerate bipartite classes:** one-side degree $\le 2$ (all-but-one, Füredi; AKS, `arXiv:1306.5167`); complexity $\le 2$ and $(2,t)$-blownup trees (Grzesik–Janzer–Nagy, `arXiv:1904.07219`); tree-degenerate graphs with parent sets $\le 2$ (Jiang–Longbrake, `arXiv:2201.10699`); grids, cylinders, prisms $\ell \ge 4$ (BJST; Gao–Janzer–Liu–Xu, `arXiv:2303.13380`); same-side vertex-gluings / critical graphs (Dong–Gao–Liu, `arXiv:2501.12953`); symmetric edge-gluings (Jin–Longbrake–Yepremyan, `arXiv:2507.16804`); $2$-star-flip graphs incl. tree products (Wang–Yang, `arXiv:2607.28295`, constant $O(v)$); and $K_{3,3}$-free chordal bipartite graphs with $\mathrm{ex}(n, H) \le \sqrt{v}\,n^{3/2}$ (MM `23kttv`, Dec. 2026).

## Result

All theorems below are proved by hand for every integer $n \ge 1$.

1. **Theorem 1 (Treewidth $\le 2$ / Series-Parallel / $K_4$-Minor-Free):** For every bipartite graph $H$ on $v \ge 1$ vertices of treewidth at most $2$ (not necessarily connected) and every $n \ge 1$,
   $$\mathrm{ex}(n, H) \le \sqrt{5v}\, n^{3/2}.$$
   The $\sqrt{v}$ dependence is sharp up to an absolute constant factor via $K_{2, v-2}$ (Füredi).
2. **Corollary 1.1 (Bipartite Outerplanar Graphs):** Every bipartite outerplanar graph $H$ on $v \ge 1$ vertices satisfies $\mathrm{ex}(n, H) \le \sqrt{3v}\, n^{3/2}$ for all $n \ge 1$.
3. **Theorem 2 (Unified $(2, k)$-Codegree-Constructible Class):** If a bipartite graph $H$ on $v \ge 2$ vertices admits a spanning supergraph $T = (V(H), E_1 \sqcup E_2)$ ($E(H) \subseteq E_1$ bichromatic, $E_2$ monochromatic) built from one edge via (R1) pair-join to an $E_2$-edge or $\le 1$ $E_1$-neighbor, (R2) star-closure at one $E_1$-neighbor plus $\le k$ $E_2$-neighbors inside its neighborhood, and (R3, $k \ge 2$) monochromatic pair-closure on an $E_2$-edge, then $\mathrm{ex}(n, H) \le \sqrt{(2k+1)v}\, n^{3/2}$ for all $n \ge 1$. This unifies Theorem 1 ($k = 2$), Corollary 1.1 ($k = 1$), and Füredi's universal graph $U^+(s, 2, t)$ ($k = s - 1$).
4. **Theorem 3 (Strict Separation):** An explicit $60$-vertex, $99$-edge, $2$-connected, planar, bipartite series-parallel graph $G_{\mathrm{2c}}$ is not a subgraph of any (i) $2$-star-flip graph, (ii) tree-degenerate graph with parent sets $\le 2$ or $(2,t)$-blownup tree, (iii) complete $2$-degenerate graph of complexity $\le 2$, (iv) chordal bipartite graph (it has an induced $C_6$), or (v) one-side all-but-one degree-$\le 2$ graph.

## Method

- **Codegree-Rich Subgraph Lemma (Lemma 1):** Given $m > \sqrt{2(M-1)/\varepsilon}\,n^{3/2}$, iteratively delete vertices of degree $< d_0 = m/(2n)$ (removing $< m/2$ edges) and edges $xy$ for which more than $\varepsilon d(y)$ neighbors $z \in N(y)\setminus\{x\}$ have $d(x, z) < M$. Each edge deletion decrements $d(x, z)$ on $> \varepsilon d_0$ distinct unordered pairs while their codegree is $\le M - 1$, bounding Rule-2 deletions by $(M-1)\binom{n}{2}/(\varepsilon d_0) < m/2$, leaving a nonempty subgraph $G'$ with $\delta(G') \ge d_0$ and fractional codegree retention $1 - \varepsilon$ inside every neighborhood. Setting $M = v - 2$, $\varepsilon = 2/(2k+1)$ yields $(1 - k\varepsilon)d_0 > v$ for all $n \ge 1$, allowing greedy injective embedding of any $(2, k)$-codegree-constructible graph.
- **Separation Proofs:** For $2$-star-flip graphs, we prove three general structural obstructions for the canonical homomorphism $\pi : F \to R$ onto the seed tree (Lemmas S0–S3), showing that any vertex $u$ not adjacent to a seed neighbor $\beta$ has $|\pi(N_F(N_F(u) \cap \pi^{-1}(\beta)))| \le 2$; $G_{\mathrm{2c}}$ violates this while also obstructing block-tree parent bounds and $\mathrm{peel}^2$ complexity.

## How to check

Run `sh run_all.sh` (< 5 s, pure Python 3 stdlib). Two independent scripts without `assert`: `verify_primary.py` (exact `Fraction` inequality audits + planted-mutation controls, bitmask Lemma 1 + embedding tests incl. adversarial both-rules host and $C_4$-free $\mathrm{PG}(2,q)$ negative controls, $G_{\mathrm{2c}}$ separation checks, and 100 random outerplanar triangulations) and `verify_independent.py` (matrix-$A^2$ codegree engine, explicit 58-bag width-2 tree decomposition axiom verifier, $U^+(4,2,1)$ embedding for $k=3$, and negative controls).

## What is not ours

The disproofs of Problem #113 (Janzer; OpenAI), all prior $O(n^{3/2})$ classes cited above, the two-rule edge-pruning paradigm (Gao–Janzer–Liu–Xu, Lemma 2.6), and the classical treewidth-$\le 2$ / outerplanar characterizations.

## Status

Partial result related to the already-disproved Erdős Problem #113: proves sharp all-$n$ $O(\sqrt{v}\,n^{3/2})$ Turán bounds for all bipartite graphs of treewidth $\le 2$ (and $(2,k)$-codegree-constructible graphs) with strict separation from prior classes. Does not extend directly to treewidth $r \ge 3$ ($n^{2-1/r}$).
