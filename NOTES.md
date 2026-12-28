# Research Notes — Erdős Problem #113 (and Target Screening Log)

## 1. Screening of Target #128 (Skipped / Saturated)
Before selecting #113, target #128 ($250, sparse halves in triangle-free graphs) was screened:
- `python3 ops/mm.py 128` -> `128 | open for partials | counted partials: 14 | set aside: 1`
- `python3 ops/status.py 128` -> `status: open | claims 4: 1995_03_01_krivelevich, 2006_01_05_keevash_sudakov, 2013_11_22_norin_yepremyan, 2021_04_19_razborov`
- `COUNTED.md` had **16 entries** on #128 (`r05jsv`, `3gp8t7`, `chhe6p`, `jzgvaf`, `0e5xnb`, `eg6ak3`, `mpbdze`, `3jw65a`, `ykzj55`, `rmnywy`, `3pveay`, `tq8xca`, `eqg2k7`, `hsmseq`, `j5ahms`, `sso0m8`), almost all from Dec 21–28, 2026.
- `python3 ops/ghtree.py 128`: `lefttosolve2/open-math-agents` (242 files), `rjwalters/lean-genius` (19 files), `grandchallenge/MATH-PROGRAMME` (3 files).
- `sh ops/ghprior.sh 128`: 35+ dedicated #128 repos (including Dec 28 repos, unconditional bounds down to 23/1000, C5-free bounds 1/85 -> 1/90, Vega graphs, Kneser blow-ups, 4-colorable, near-biregular 3-colorable, orders up to 26).
- `python3 -I ops/prior.py 'Erdős Problem 128' 'sparse halves triangle-free' 'sparse half odd girth'`: 87 DataCite hits on #128 and a Dec 24, 2026 arXiv paper (`2612.40887`).
- Decision: #128 is heavily saturated with active daily submissions; moved to the next target #113 ($500, only 1 counted partial).

---

## 2. Initial Prior-Art Scan for #113 (Section 1 of BRIEF)
- `python3 ops/mm.py 113` -> `113 | open for partials | counted partials: 1 | set aside: 0`
- `python3 ops/status.py 113` -> `113 | status: solved | claim: disproved | updated 2026-12-05 | claims 2: 2021_09_13_janzer, 2026_10_06_openai`
- `COUNTED.md` entry: `23kttv (2026-12-27, VERIFIED)` by ToskElCalcetin.
  - Read full review via `python3 -I ops/rev.py 23kttv` and submission page `https://erdosproblemaday.com/submission/23kttv`.
  - Summary of `23kttv`: proves for chordal bipartite $G$ (bipartite, no induced cycle $\ge 6$) on $v$ vertices that $G$ is $2$-degenerate $\iff G$ has no $K_{3,3}$, in which case $\mathrm{ex}(n, G) \le \sqrt{v}\,n^{3/2}$ for all $n$, and (assuming Brown's theorem on $K_{3,3}$) $\mathrm{ex}(n, G) = O(n^{3/2}) \iff G$ is $2$-degenerate. Uses a cut lemma + rich $4$-cycle family.
- Exact statement fetched from `FormalConjectures/ErdosProblems/113.lean` and `https://erdosproblemaday.com/problem/113` (`https://erdosproblemaday.com/report/113` returned `Not found`).
- `python3 ops/ghtree.py 113`:
  - `grandchallenge/MATH-PROGRAMME`: `governance/erdos_compendium/editorial/0113.md` (read; summarizes Janzer's disproof).
  - `rjwalters/lean-genius`: 4 files including `erdos-113-oq-01.json` (read; axiom elimination on Janzer's disproof, no new graph class).
  - `plby/lean-proofs`: 47 files (formalization of Janzer's disproof).
  - `s-vlaude-netizen/math`: false positive (`part_113.txt` for #1016).
- `sh ops/ghprior.sh 113`: Only `vibemathing/problem-erdosproblems-113` (checked `result-library/records/results.jsonl`: empty) and `plby/lean-proofs` (Janzer formalization); other hits are problems #1130–#1139 and #36.
- `python3 -I ops/ztitle.py 113`: 747 total, 500 read; 0 hits about Erdős #113 (only #36 a(113)=44 and unrelated records).
- `python3 -I ops/hexagrep.py '2-degenerate|degenerate.*bipartite|Janzer|n\^\{3/2\}|Erdos.*113' 'chordal bipartite|ex\(n;H\)'`: 0 matches.
- `grep -iE '(^|[^0-9])113([^0-9]|$)|degenerate|janzer|turan' ops/nistal.txt`: only an unrelated Turán interpolation entry.
- `python3 -I ops/prior.py 'Erdős Problem 113' '2-degenerate bipartite Turan' 'minimum degree 3 Turan Janzer'`:
  - DataCite: 23 hits for `'Erdős Problem 113'` (none about #113), 0 hits for `'2-degenerate bipartite Turan'`, 0 hits for `'minimum degree 3 Turan Janzer'`.
  - OpenAlex: surfaced `10.5281/zenodo.25581230` (*Turán exponents of layered graphs with bounded parent sets*, Bernardo Quintero, Dec 23, 2026); checked abstract via DataCite API — studies layered graphs with $r$ parents in the preceding layer and upper exponent $2 - 1/(r+1)$ / $2 - 1/(r+2)$, unrelated to treewidth $\le 2$ or $O(n^{3/2})$ for $r = 2$.

### Papers Opened and Read
1. Janzer (`arXiv:2109.06110`, PDF downloaded via `ops/axget.py`): disproof of "only if" via $3$-regular graphs with $\mathrm{ex} = O(n^{4/3+\varepsilon})$; Concluding Remarks Conjecture 3.1 (odd $r \ge 5$).
2. Füredi–Simonovits (`arXiv:1306.5167`, PDF downloaded via `ops/axget.py`): searched full 204k-char text for `series`, `parallel`, `treewidth`, `outerplanar`, `2-tree`, `chordal`, `2-degenerate`, `r-degenerate` — 0 hits for treewidth/series-parallel/outerplanar/2-tree/chordal. Read Section 7.3 (Füredi's $U^+(k,r,t)$ theorem, AKS Theorem 7.19).
3. Grzesik–Janzer–Nagy (`arXiv:1904.07219`, PDF downloaded via `ops/axget.py`): read in full (complexity $\le 2$, blow-ups of trees, $(r,t)$-blownup trees).
4. Jiang–Longbrake (`arXiv:2201.10699`, PDF downloaded via `ops/axget.py`): read pages 1–5 (Definition 1.8 tree-degenerate graphs, Theorem 1.9).
5. Gao–Janzer–Liu–Xu (`arXiv:2303.13380`, PDF downloaded via `ops/axget.py`): read pages 1–10 and 21–25 (prisms, honeycombs, grids, cylinders, Lemma 2.6 two-rule deletion on $N(u)\times N(v)$, Section 6 open questions).
6. Dong–Gao–Liu (`arXiv:2501.12953`, PDF downloaded via `ops/axget.py`): read in full (vertex gluing Theorem 1.5, critical $2$-degenerate graphs Theorem 1.8, open question on 8-vertex Figure 1 graph $D_8$).
7. Jin–Longbrake–Yepremyan (`arXiv:2507.16804`, PDF downloaded via `ops/axget.py`): read pages 1–4 (edge gluing Theorem 1.7; gives existence of *some* orientation in the 2-element gluing family unless symmetric).
8. Wang–Yang (`arXiv:2607.28295`, PDF downloaded via `ops/axget.py`): read in full (11 pages; $r$-star-flip graphs Definition 1.3, Theorem 1.4 with $O(v)$ leading constant for $r=2$, Theorem 1.5 Cartesian product of trees, Additional Note on p. 3 after OpenAI's counterexample).
9. OpenAI (`https://cdn.openai.com/pdf/ten-proofs-oai.pdf`, robots.txt checked first -> 404/allowed): read Chapter 10 (Theorem 1.2: layered 2-degenerate bipartite counterexample with $\mathrm{ex}(n, H) \ge c n^{3/2+\varepsilon}$).

---

## 3. Post-Result Prior-Art Searches (Section 4 of BRIEF)
All queries below were run after finalizing the exact results (bipartite treewidth $\le 2$, series-parallel, outerplanar, $K_4$-minor-free, $(2,k)$-codegree-constructible, $2$-star-flip separation):

### A. `sh ops/ghname.sh` (8 short queries)
1. `'series-parallel turan'` -> 0 results.
2. `'treewidth turan'` -> 0 results.
3. `'outerplanar turan'` -> 0 results.
4. `'2-degenerate turan'` -> 0 results.
5. `'janzer 2-degenerate'` -> 0 results.
6. `'wang star-flip'` -> 0 results.
7. `'chordal bipartite erdos'` -> 0 results.
8. `'erdos 113'` -> only `vibemathing/problem-erdosproblems-113` (empty results) and #1130–#1139 repos.

### B. `gh api -X GET search/issues` (5 queries)
1. `q='"Erdos 113" OR "Erdős 113" OR "#113" degenerate'` -> 0 mathematical #113 hits (only software PRs #113).
2. `q='repo:1337isnot1337/solved-conjectures 113'` -> 0 hits on Erdős #113.
3. `q='series-parallel OR "treewidth 2" turan'` -> 0 relevant hits.
4. `q='2-degenerate bipartite turan'` -> hits only on OpenAI's #146 disproof (`We-Solve/research#1199`, `facebookresearch/atlas-lean#31326`), GCL provenance audits (`#1382`, `#1415`), and Zarankiewicz / $C_4$ PRs; 0 hits on treewidth $\le 2$ / series-parallel / outerplanar.
5. `q='repo:1337isnot1337/solved-conjectures "2-degenerate" OR "series-parallel" OR "treewidth" OR "outerplanar"'` -> 0 hits on bipartite Turán numbers (only minor-closed blowups, weak diameter coloring, 3D grids, Chvátal toughness).

### C. All Branches and Trees of Related Repositories
- `ToskElCalcetin/erdos-lean`: only branch `main`; under `problems/Erdos113/` only `ChordalBipartite`.
- `plby/lean-proofs`: branches `Erdos119, Erdos990, cdc, favorite, main, mw, other, other2, unit-fractions`; Problem 113 files formalize Janzer's disproof.
- `vibemathing/problem-erdosproblems-113`: only branch `main`; `result-library/records/results.jsonl` is empty.

### D. `python3 -I ops/dcs.py` (12 DataCite queries across two batches)
Batch 1:
- `descriptions.description:"series-parallel" AND descriptions.description:"Turan"` -> 0 hits.
- `descriptions.description:"treewidth" AND descriptions.description:"2-degenerate"` -> 11 hits (none on bipartite Turán numbers).
- `descriptions.description:"outerplanar" AND descriptions.description:"3/2"` -> 24 hits (domination/packing, outerplanar induced paths, etc.; 0 on bipartite Turán numbers).
- `titles.title:"series-parallel" AND titles.title:"Turan"` -> 0 hits.
- `descriptions.description:"K_4-minor" AND descriptions.description:"bipartite"` -> 4 hits (signed graph homomorphisms `1811.03807`, etc.; 0 on Turán numbers).
- `descriptions.description:"star-flip"` -> 5 hits (only Wang–Yang `2607.28295` and unrelated records).

Batch 2 (author surnames + exact object terms):
- `creators.name:Janzer AND descriptions.description:"2-degenerate"` -> 1 hit (`2109.06110`).
- `creators.name:Wang AND descriptions.description:"star-flip"` -> 1 hit (`2607.28295`).
- `creators.name:Longbrake` -> 29 hits (all checked: `2201.10699`, `2507.16804`, `2607.19607`, `2604.02264`, `2611.08432`, etc.; none on treewidth $\le 2$ / series-parallel / outerplanar).
- `descriptions.description:"partial 2-tree" AND descriptions.description:"bipartite"` -> 0 hits.
- `descriptions.description:"2-degenerate" AND descriptions.description:"3/2"` -> 36 hits (checked titles; includes Kang `2612.24129` on oscillating leading coefficients, `2607.19607` rational exponents near 3/2, `2109.06110`, `2201.10699`, `2507.16804`; 0 hits on treewidth $\le 2$ / series-parallel / outerplanar).
- `descriptions.description:"series-parallel" AND descriptions.description:"extremal"` -> 12 hits (none on bipartite Turán numbers).

### E. Web Searches
Multiple targeted searches for `"series-parallel"`, `"outerplanar"`, `"treewidth 2"`, `"partial 2-tree"`, `"K_4-minor-free"` combined with `"Turán number"`, `"ex(n, H)"`, `"3/2"`, `"2-degenerate"`, and author names (`Füredi`, `Simonovits`, `Conlon`, `Lee`, `Janzer`, `Alon`, `Krivelevich`, `Sudakov`, `Dong`, `Gao`, `Liu`) found no prior proof of $\mathrm{ex}(n, H) = O(n^{3/2})$ for bipartite graphs of treewidth $\le 2$ or outerplanar bipartite graphs.

---

## 4. Failed Attempts, Obstructions Found, and Bugs Caught

1. **Dong–Gao–Liu's 8-vertex critical $2$-degenerate graph $D_8$ (`arXiv:2501.12953`, Figure 1):**
   - Verified that $8$ is the minimum possible vertex count for any critical $2$-degenerate bipartite graph, and that $D_8$ is not chordal bipartite (contains induced $C_6$), not complexity $\le 2$ (has complexity $3$), and not a subgraph of any $2$-star-flip graph (using our forest property on $F[\pi^{-1}(\alpha), \pi^{-1}(\beta)]$ and Lemma S2).
   - Attempted to prove $\mathrm{ex}(n, D_8) = O(n^{3/2})$ using our Lemma 1 subgraph $G'$ localized to the neighborhood $L = N_{G'}(y_2)$ of a hub vertex $y_2$ and bipartite graph $B_{y_2} = G'[L, R]$.
   - **Found an explicit local obstruction:** inside $B_{y_2}$, $\overline{E_2}(L)$ can consist of disjoint complete $k$-partite graphs on parts of constant size $t = C^2$ (so max degree in $\overline{E_2}(L)$ is $(k-1)t \ll \varepsilon D = \Theta(\sqrt{n})$), with every $y \in R$ connecting to a pair $\{x_1, x_2\}$ plus one clique part $P_i \subseteq L$ (so every pair inside $N_{B_{y_2}}(y)$ is in $E_2(L)$, zero bad 2-paths, degrees $\Theta(C^2)$, yet every $z_1 \in P_i, z_2 \in P_j$ across distinct $y_1, y_3 \in Y(x_1, x_2)$ lies in $\overline{E_2}(L)$, giving zero copies of $D_8$ with hub $y_2$). Abandoned local single-hub attack on $D_8$.

2. **Extension of Lemma 1 to treewidth $r \ge 3$ (exponent $2 - 1/r$):**
   - The two-rule deletion generalizes cleanly to $r$-set codegrees: deleting edges $xy$ when $> \varepsilon \binom{d(y)-1}{r-1}$ of the $(r-1)$-subsets $S \subseteq N(y)\setminus\{x\}$ satisfy $d(\{x\}\cup S) < M$ gives a nonempty $G'$ whenever $m > C(r, \varepsilon) M^{1/r} n^{2-1/r}$.
   - However, for $r \ge 3$, $r - 1 \ge 2$: for a fixed $x \in N(y)$, almost all *pairs* $\{u, z\} \subseteq N(y)$ are good with $x$, rather than almost all *single vertices* $z$ for a fixed *pair* $\{x, u\}$! Thus we cannot intersect good sets for a fixed pair $\{x, u\}$ inside $N(y)$ (nor inside $N(u_1) \cap N(u_2)$, which has size $\sim n^{1/3} \ll d(y) \sim n^{2/3}$). This explains structurally why $r = 2$ (where $r - 1 = 1$) works cleanly for all treewidth-$2$ bipartite graphs while $r \ge 3$ only yields cliques $K_s^{(r)}$ inside $N(y)$ (recovering Füredi's $U^+(s, r, t)$).

3. **Designing the Separation Graph $G_{\mathrm{2c}}$:**
   - First attempt $H^*$ (14 vertices, 2-connected, treewidth 2) cleanly failed tree-degenerate ($r \le 2$), **but** turned out to BE a $2$-star-flip graph (starting from seed path $a_1-b_1-a_2-b_2-a_3-b_3$ and flipping $b_1, b_2, a_2, a_3$ twice each)!
   - Second attempt $G_{\mathrm{sep}}$ (53 vertices, treewidth 2) cleanly failed $2$-star-flip (via Lemmas S0–S3), **but** turned out to BE a subgraph of a $(2, t)$-blownup tree, and had cut-vertices!
   - Final construction $G_{\mathrm{2c}}$ (60 vertices, 99 edges): attached the $K_{2,3}$ and $S_3$ gadgets directly onto the edges $a_1 u_1, a_1 u_2$ of $H^*$. This preserves treewidth $2$ AND $2$-connectivity AND planarity, while simultaneously failing all five prior classes (and having $\mathrm{peel}^2$ size $6 > 4$).

4. **Micro-edge-cases caught during self-audit:**
   - *Disconnected graphs in Theorem 2*: when rule (R1) places a vertex $v_j$ with $0$ earlier neighbors, choosing $\phi(v_j)$ from *arbitrary* vertices of $V(G') \setminus W$ could land on an isolated vertex of $G'$, breaking $d_{G'}(\phi(v_j)) \ge d_0$ when later neighbors attach to $v_j$. Fixed by adding invariant (I1): every $\phi(v_i)$ is chosen among the $> v$ non-isolated vertices of $G'$.
   - *Case $n < v$ and $v \in \{1, 2, 3\}$*: explicitly verified both by hand and over exact `Fraction` in `verify_primary.py`.
   - *Constants optimization*: optimizing $\alpha \in (0, 1)$ and $\varepsilon \in (0, 1/k)$ at $\alpha = 1/2, \varepsilon = 2/(2k+1)$ gives $C = \sqrt{2k+1}$ ($\sqrt{5}$ for $k=2$, $\sqrt{3}$ for $k=1$). Optimizing $\alpha$ jointly for $k=2$ only nudges $C^2$ from $5$ to $\approx 4.9495$, so $\alpha = 1/2$ is far cleaner.

## 5. Doubts / Remaining Questions
- Could every bipartite graph of treewidth $\le 2$ satisfy $\mathrm{ex}(n, H) \le \sqrt{v}\, n^{3/2}$ (matching `23kttv`'s constant $1$ for chordal bipartite) or even $(1/2 + o(1))\sqrt{v}\,n^{3/2}$? Our deletion method requires $C \ge \sqrt{5}$ (for general treewidth $2$) and $C \ge \sqrt{3}$ (for outerplanar) because of the $1/2$ split between Rule 1 and Rule 2 and the $2\varepsilon$ union bound in Rule (R3); a finer counting or rich-4-cycle method might sharpen the absolute constant.
- Does every bipartite graph of treewidth $\le r$ ($r \ge 3$) satisfy $\mathrm{ex}(n, H) = O_H(n^{2 - 1/r})$? This remains an intriguing open question in light of OpenAI's counterexample (whose treewidth grows with $L_0$).
