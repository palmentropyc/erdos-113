# Sharp All-$n$ Turán Bounds for Bipartite Graphs of Treewidth at Most $2$ and $(2,k)$-Codegree-Constructible Graphs (Related to Erdős Problem #113)

## 1. Statement of Erdős Problem #113 and Current Status

**Erdős Problem #113** (Erdős–Simonovits; formalized in [Formal Conjectures `113.lean`](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/113.lean)) asked:

> Let $H$ be a bipartite graph. Is it true that $\mathrm{ex}(n, H) = O_H(n^{3/2})$ if and only if $H$ is $2$-degenerate (i.e., every nonempty subgraph of $H$ has a vertex of degree at most $2$)?

**Status of the original problem:** Both directions of Problem #113 are already **disproved** in full generality by prior work:
- The "only if" direction was disproved by Janzer ([arXiv:2109.06110](https://arxiv.org/abs/2109.06110)), who constructed, for every $\varepsilon > 0$, a $3$-regular bipartite graph $H$ with $\mathrm{ex}(n, H) = O_H(n^{4/3 + \varepsilon})$.
- The "if" direction (which is also the $r = 2$ case of Erdős's degeneracy conjecture, Problem #146) was disproved by OpenAI ([Ten Advances, Chapter 10](https://cdn.openai.com/pdf/ten-proofs-oai.pdf), Theorem 1.2), who constructed a connected bipartite $2$-degenerate graph $H$ and constants $c, \varepsilon > 0$ such that $\mathrm{ex}(n, H) \ge c n^{3/2 + \varepsilon}$ for all sufficiently large $n$.

As emphasized in the Additional Note of Wang and Yang ([arXiv:2607.28295](https://arxiv.org/abs/2607.28295), p. 3), this shifts attention to the natural problem of characterizing broad, structural classes of $2$-degenerate bipartite graphs for which the bound $\mathrm{ex}(n, H) = O_H(n^{3/2})$ does hold, together with sharp dependence on $v = |V(H)|$.

## 2. What Was Known

Previously established classes of $2$-degenerate bipartite graphs satisfying $\mathrm{ex}(n, H) = O_H(n^{3/2})$ include:
1. Bipartite graphs in which all vertices (or all but one vertex) in one bipartition class have degree at most $2$ (Füredi; Alon–Krivelevich–Sudakov, as reviewed in [Füredi–Simonovits, arXiv:1306.5167](https://arxiv.org/abs/1306.5167), Theorem 7.15 and Corollary 7.17).
2. Complete $2$-degenerate bipartite graphs of complexity at most $2$, $2$-degenerate blow-ups of trees, and $(2,t)$-blownup trees (Grzesik–Janzer–Nagy, [arXiv:1904.07219](https://arxiv.org/abs/1904.07219), Theorems 1.5, 1.7, 1.9), generalized to tree-degenerate graphs with parent sets of size at most $2$ (Jiang–Longbrake, [arXiv:2201.10699](https://arxiv.org/abs/2201.10699), Theorem 1.9).
3. Grids $P_t \square P_t$ (Bradač–Janzer–Sudakov–Tomon, as cited in [arXiv:2303.13380](https://arxiv.org/abs/2303.13380)), quadrangulated cylinders, and prisms $C_{2\ell} \square K_2$ for $\ell \ge 4$ (Gao–Janzer–Liu–Xu, [arXiv:2303.13380](https://arxiv.org/abs/2303.13380), Theorems 1.1, 1.3, 1.4).
4. Infinitely many critical $2$-degenerate graphs built from prisms and same-side vertex-gluings of identical copies (Dong–Gao–Liu, [arXiv:2501.12953](https://arxiv.org/abs/2501.12953), Theorems 1.5, 1.8) and symmetric edge-gluings (Jin–Longbrake–Yepremyan, [arXiv:2507.16804](https://arxiv.org/abs/2507.16804), Theorem 1.7).
5. $2$-star-flip graphs, including all Cartesian products of two trees $T \square S$ (Wang–Yang, [arXiv:2607.28295](https://arxiv.org/abs/2607.28295), Theorems 1.4 and 1.5, giving a leading constant $O(v)$ in $v = |V(H)|$ for large $n$).
6. $2$-degenerate (equivalently $K_{3,3}$-free) chordal bipartite graphs, with bound $\mathrm{ex}(n, H) \le \sqrt{v}\,n^{3/2}$ for all $n$ (ToskElCalcetin, [submission `23kttv`](https://erdosproblemaday.com/submission/23kttv), Dec. 2026).

## 3. Main Results

All theorems below are **proved by hand** for every integer $n \ge 1$ with explicit constants, and independently checked computationally by two separately written Python verifiers.

Recall that a graph $H$ has **treewidth at most $2$** if and only if it is a series-parallel graph (equivalently, $K_4$-minor-free, or a partial $2$-tree). Every graph of treewidth at most $2$ is $2$-degenerate and planar.

### Theorem 1 (Bipartite Graphs of Treewidth at Most $2$, All $n \ge 1$)
Let $H$ be any bipartite graph on $v \ge 1$ vertices with treewidth at most $2$ (not necessarily connected). Then for every integer $n \ge 1$,
$$\mathrm{ex}(n, H) \le \sqrt{5v}\, n^{3/2}.$$
Moreover, the dependence $\sqrt{v}$ is sharp up to an absolute constant factor: for every $v \ge 4$, the complete bipartite graph $K_{2, v-2}$ is bipartite of treewidth $2$ and satisfies $\mathrm{ex}(n, K_{2, v-2}) = \bigl(\tfrac{1}{2} - o(1)\bigr)\sqrt{v - 3}\, n^{3/2}$ (Füredi, as quoted in [Füredi–Simonovits, arXiv:1306.5167](https://arxiv.org/abs/1306.5167), Section 3 / Section 7.3).

### Corollary 1.1 (Bipartite Outerplanar Graphs, All $n \ge 1$)
Let $H$ be any bipartite outerplanar graph on $v \ge 1$ vertices (not necessarily $2$-connected or connected). Then for every integer $n \ge 1$,
$$\mathrm{ex}(n, H) \le \sqrt{3v}\, n^{3/2}.$$

Both Theorem 1 and Corollary 1.1 are instances of a unified elementary embedding theorem that also recovers Füredi's universal-graph bound $\mathrm{ex}(n, U^+(s, 2, t)) = O(\sqrt{sv}\,n^{3/2})$ (which gives $O(s^{3/2} n^{3/2})$ for $U^+(s, 2, 1)$).

### Definition ($(2, k)$-Codegree-Constructible Bipartite Graphs)
Fix an integer $k \ge 1$. Let $H = (V(H), E(H))$ be a bipartite graph on $v \ge 2$ vertices equipped with a proper $2$-coloring $c : V(H) \to \{0, 1\}$. We say that $H$ is **$(2, k)$-codegree-constructible** if there exist a spanning supergraph $T = (V(H), E_1 \sqcup E_2)$ of $H$—where every edge in $E_1$ is bichromatic ($c(u) \ne c(w)$), $E(H) \subseteq E_1$, and every edge in $E_2$ is monochromatic ($c(u) = c(w)$)—and a vertex ordering $v_1, v_2, \dots, v_v$ of $V(H)$ such that:
- $v_1 v_2 \in E_1 \cup E_2$; and
- for every $j \in \{3, \dots, v\}$, setting $U_j := \{v_1, \dots, v_{j-1}\}$, the back-neighborhood $N_T(v_j) \cap U_j$ obeys one of three rules:
  - **(R1 — Pair-join):** $v_j$ has no $E_2$-neighbors in $U_j$, and either at most one $E_1$-neighbor in $U_j$, or exactly two $E_1$-neighbors $u, w \in U_j$ satisfying $uw \in E_2$.
  - **(R2 — Star-closure):** $v_j$ has exactly one $E_1$-neighbor $y \in U_j$ and $s \in \{0, 1, \dots, k\}$ $E_2$-neighbors $u_1, \dots, u_s \in U_j$ such that $u_r y \in E_1$ for every $r \in \{1, \dots, s\}$.
  - **(R3 — Monochromatic pair-closure, permitted only when $k \ge 2$):** $v_j$ has no $E_1$-neighbors in $U_j$ and exactly two $E_2$-neighbors $u, w \in U_j$ satisfying $uw \in E_2$.

Every $(2, k)$-codegree-constructible graph is $2$-degenerate (removing vertices in reverse order $v_v, \dots, v_1$ gives back-degree at most $2$ in $E_1 \supseteq E(H)$ at every step).

### Theorem 2 (Unified All-$n$ Bound for $(2, k)$-Codegree-Constructible Graphs)
Let $k \ge 1$ and $v \ge 2$ be integers. If $H$ is a $(2, k)$-codegree-constructible bipartite graph on $v$ vertices, then for every integer $n \ge 1$,
$$\mathrm{ex}(n, H) \le \sqrt{(2k + 1) v}\, n^{3/2}.$$

### Theorem 3 (Strict Separation from Prior $O(n^{3/2})$ Classes)
There exists an explicit $60$-vertex, $99$-edge, **$2$-connected, planar, bipartite series-parallel (treewidth $2$)** graph $G_{\mathrm{2c}}$ such that $G_{\mathrm{2c}}$ is **not** a subgraph of any:
1. $2$-star-flip graph (Wang–Yang, [arXiv:2607.28295](https://arxiv.org/abs/2607.28295));
2. tree-degenerate graph with parent sets of size at most $2$ (Jiang–Longbrake, [arXiv:2201.10699](https://arxiv.org/abs/2201.10699)) or $(2, t)$-blownup tree (Grzesik–Janzer–Nagy, [arXiv:1904.07219](https://arxiv.org/abs/1904.07219));
3. complete $2$-degenerate bipartite graph of complexity at most $2$ (Grzesik–Janzer–Nagy, [arXiv:1904.07219](https://arxiv.org/abs/1904.07219), Definition 1.4);
4. chordal bipartite graph (ToskElCalcetin, [`23kttv`](https://erdosproblemaday.com/submission/23kttv));
5. bipartite graph in which all but at most one vertex in one bipartition class have degree at most $2$ (Füredi; Alon–Krivelevich–Sudakov).

Moreover, for every integer $s \ge 1$, the complete $4$-ary tree $T_{4, s+1}$ (bipartite, outerplanar, treewidth $1$) has Grzesik–Janzer–Nagy complexity strictly greater than $s$, and attaching $T_{4, s+1}$ to $G_{\mathrm{2c}}$ yields bipartite series-parallel graphs of arbitrarily high complexity failing (1)–(5) simultaneously.

---

## 4. Proofs

### 4.1 Codegree-Rich Subgraph Lemma

**Lemma 1 (Codegree-Rich Subgraph Lemma).**
*Let $n \ge 1$ and $M \ge 2$ be integers, let $\varepsilon \in (0, 1)$, and let $G = (V, E)$ be an $n$-vertex simple graph with $m = e(G)$ edges satisfying*
$$m > \sqrt{\frac{2(M - 1)}{\varepsilon}}\, n^{3/2}.$$
*Set $d_0 := \frac{m}{2n}$. Then $G$ contains a spanning subgraph $G'$ on $V$ with $e(G') \ge 1$ such that:*
1. *Every non-isolated vertex $y \in V$ of $G'$ satisfies $d_{G'}(y) \ge d_0$.*
2. *For every ordered adjacent pair $(x, y)$ in $G'$ (i.e., $xy \in E(G')$), the set $\{z \in N_{G'}(y) \setminus \{x\} : d_{G'}(x, z) < M\}$ has size at most $\varepsilon\, d_{G'}(y)$.*

*Proof.* Note that $m > 0$ since $M \ge 2$, $\varepsilon > 0$, and $n \ge 1$. Starting from $G_0 := G$, we construct a sequence of graphs $G_0 \supset G_1 \supset \dots$ on vertex set $V$ by repeatedly applying the first applicable rule:
- **Rule 1:** If there exists $y \in V$ with $1 \le d_{G_i}(y) < d_0$, let $G_{i+1}$ be obtained from $G_i$ by deleting all edges incident to $y$.
- **Rule 2:** Otherwise, if there exists an ordered adjacent pair $(x_i, y_i)$ with $x_i y_i \in E(G_i)$ such that the set
  $$B_i := \{z \in N_{G_i}(y_i) \setminus \{x_i\} : d_{G_i}(x_i, z) < M\}$$
  satisfies $|B_i| > \varepsilon\, d_{G_i}(y_i)$, let $G_{i+1} := G_i - x_i y_i$.
- If neither rule applies, terminate and set $G' := G_i$.

Each step removes at least one edge, so the process terminates in at most $m$ steps, and at termination properties (1) and (2) hold by construction. It remains to show that $e(G') \ge 1$.

Let $m_1$ be the total number of edges removed by Rule 1, and let $I_2$ be the set of step indices at which Rule 2 is applied, with $m_2 := |I_2|$ edges removed by Rule 2.

*Bounding $m_1$:* After Rule 1 is applied to a vertex $y$, $y$ becomes isolated ($d(y) = 0$) and remains isolated forever since edges are only deleted. Hence each vertex $y \in V$ triggers Rule 1 at most once, removing strictly fewer than $d_0$ edges when it does. If Rule 1 is never applied, $m_1 = 0 < m/2$; if it is applied $r \ge 1$ times, then $m_1 < r d_0 \le n d_0 = m/2$. Thus $m_1 < m/2$ in all cases.

*Bounding $m_2$:* Fix any $i \in I_2$. Because Rule 1 does not apply to $G_i$ and $x_i y_i \in E(G_i)$, we have $d_{G_i}(y_i) \ge d_0$, and therefore
$$|B_i| > \varepsilon\, d_{G_i}(y_i) \ge \varepsilon\, d_0.$$
For each $z \in B_i$, we have $z \ne x_i$, so $\{x_i, z\} \in \binom{V}{2}$, and distinct vertices $z \in B_i$ yield $|B_i|$ pairwise distinct unordered pairs $\{x_i, z\}$. Since $x_i y_i, y_i z \in E(G_i)$ and $G_i$ is simple (so $z \notin \{x_i, y_i\}$), $y_i$ is a common neighbor of $x_i$ and $z$ in $G_i$ and ceases to be one in $G_{i+1} = G_i - x_i y_i$; no other common neighbor of $x_i$ and $z$ is affected. Thus
$$1 \le d_{G_i}(x_i, z) \le M - 1 \quad \text{and} \quad d_{G_{i+1}}(x_i, z) = d_{G_i}(x_i, z) - 1.$$

For each unordered pair $\{u, w\} \in \binom{V}{2}$, the sequence $d_{G_0}(u, w) \ge d_{G_1}(u, w) \ge \dots \ge 0$ is a non-increasing sequence of non-negative integers. Therefore, there are at most $M - 1$ steps $i$ at which $d_{G_i}(u, w) \le M - 1$ and $d_{G_{i+1}}(u, w) = d_{G_i}(u, w) - 1$. Double-counting pairs $(i, \{u, w\})$ with $i \in I_2$ and $\{u, w\} = \{x_i, z\}$ for some $z \in B_i$ yields
$$m_2 \cdot \varepsilon\, d_0 \le \sum_{i \in I_2} |B_i| \le (M - 1) \binom{n}{2} < \frac{(M - 1) n^2}{2}.$$
(The first inequality holds with equality if $m_2 = 0$ and strictly if $m_2 \ge 1$; the last holds strictly for all $n \ge 1$ since $M - 1 \ge 1$.) Substituting $d_0 = m / (2n)$ gives
$$m_2 < \frac{(M - 1) n^2}{2 \varepsilon (m / 2n)} = \frac{(M - 1) n^3}{\varepsilon m}.$$
By hypothesis, $m^2 > \frac{2(M - 1)}{\varepsilon} n^3$, so $\frac{(M - 1) n^3}{\varepsilon m} < \frac{m}{2}$, and hence $m_2 < m/2$.

Consequently, $e(G') = m - m_1 - m_2 > m - m/2 - m/2 = 0$, so $e(G') \ge 1$. $\square$

*(Remark: The deletion mechanism adapts the two-rule edge-pruning idea of Gao–Janzer–Liu–Xu, [arXiv:2303.13380](https://arxiv.org/abs/2303.13380), Lemma 2.6, directly to the full host graph $G$ with fractional neighborhood retention $1 - \varepsilon$ and unordered pair accounting.)*

---

### 4.2 Proof of Theorem 2

*Proof of Theorem 2.* Let $k \ge 1$, let $H$ be a $(2, k)$-codegree-constructible bipartite graph on $v \ge 2$ vertices with spanning supergraph $T = (V(H), E_1 \sqcup E_2)$ and ordering $v_1, \dots, v_v$, and let $n \ge 1$.

**Small-$v$ cases ($v \in \{2, 3\}$):**
- If $v = 2$, $H$ is either $\overline{K_2}$ or $K_2$. For $n = 1$, $\mathrm{ex}(1, H) = 0$; for $n \ge 2$, every graph on $n$ vertices contains $\overline{K_2}$ and every graph with at least $1$ edge contains $K_2$, so $\mathrm{ex}(n, H) = 0 \le \sqrt{2(2k+1)}\, n^{3/2}$.
- If $v = 3$, every bipartite graph on $3$ vertices is a subgraph of $P_3 = K_{1,2}$. For $n \le 2$, $\mathrm{ex}(n, H) \le \binom{n}{2} \le 1 < \sqrt{3(2k+1)}\, n^{3/2}$. For $n \ge 3$, every graph with more than $\lfloor n/2 \rfloor$ edges has a vertex of degree at least $2$ and thus contains $P_3$, so $\mathrm{ex}(n, H) \le \lfloor n/2 \rfloor \le \sqrt{3(2k+1)}\, n^{3/2}$.

**Main case ($v \ge 4$):**
Let $G = (V, E)$ be an $n$-vertex simple graph with $m = e(G) > \sqrt{(2k + 1)v}\, n^{3/2}$. Since $G$ is simple, $m \le \binom{n}{2} < n^2 / 2$, so
$$\frac{n^2}{2} > \sqrt{(2k + 1)v}\, n^{3/2} \implies \sqrt{n} > 2\sqrt{(2k + 1)v}.$$
Set $M := v - 2 \ge 2$ and $\varepsilon := \frac{2}{2k + 1} \in (0, 1)$. Then
$$\sqrt{\frac{2(M - 1)}{\varepsilon}} = \sqrt{(2k + 1)(v - 3)} < \sqrt{(2k + 1)v},$$
so $m > \sqrt{\frac{2(M - 1)}{\varepsilon}}\, n^{3/2}$. By Lemma 1, $G$ contains a spanning subgraph $G'$ with $e(G') \ge 1$ satisfying properties (1) and (2) with
$$d_0 = \frac{m}{2n} > \frac{\sqrt{(2k + 1)v}\,\sqrt{n}}{2} > \frac{\sqrt{(2k + 1)v} \cdot 2\sqrt{(2k + 1)v}}{2} = (2k + 1)v.$$
Because $1 - k\varepsilon = 1 - \frac{2k}{2k + 1} = \frac{1}{2k + 1}$, we obtain the strict margin
$$(1 - k\varepsilon)\, d_0 > \frac{1}{2k + 1} \cdot (2k + 1)v = v.$$

Notice also that $G'$ has at least $d_0 + 1 > (2k + 1)v + 1 > v$ non-isolated vertices (pick any edge $xy \in E(G')$; then $y$ and all $d_{G'}(y) \ge d_0$ neighbors of $y$ are non-isolated).

We construct an injective map $\phi : \{v_1, \dots, v_v\} \to V(G')$ inductively for $j = 2, 3, \dots, v$ maintaining three invariants on $U_{j+1} = \{v_1, \dots, v_j\}$:
- **(I1)** $\phi(v_i)$ is non-isolated in $G'$ for every $i \in \{1, \dots, j\}$;
- **(I2)** $\phi(u)\phi(w) \in E(G')$ for every $E_1$-edge $uw$ in $T[U_{j+1}]$;
- **(I3)** $d_{G'}(\phi(u), \phi(w)) \ge M = v - 2$ for every $E_2$-edge $uw$ in $T[U_{j+1}]$.

*Base case ($j = 2$):* Pick any edge $xy \in E(G')$ (which exists since $e(G') \ge 1$).
- If $v_1 v_2 \in E_1$, set $\phi(v_1) := x$ and $\phi(v_2) := y$. Then (I1)–(I3) hold immediately.
- If $v_1 v_2 \in E_2$, by Lemma 1(1)–(2), $d_{G'}(y) \ge d_0$ and at most $\varepsilon d_{G'}(y)$ vertices $z \in N_{G'}(y) \setminus \{x\}$ satisfy $d_{G'}(x, z) < v - 2$. Since $k \ge 1$, the number of remaining vertices $z \in N_{G'}(y) \setminus \{x\}$ with $d_{G'}(x, z) \ge v - 2$ is at least
  $$(d_{G'}(y) - 1) - \varepsilon d_{G'}(y) = (1 - \varepsilon) d_{G'}(y) - 1 \ge (1 - k\varepsilon) d_0 - 1 > v - 1 \ge 3 > 0.$$
  Choose one such $z$ and set $\phi(v_1) := x$, $\phi(v_2) := z$. Both $x$ and $z$ are adjacent to $y$ in $G'$, so both are non-isolated, and $d_{G'}(x, z) \ge v - 2$.

*Inductive step ($j \in \{3, \dots, v\}$):* Assume $\phi$ is defined on $U_j = \{v_1, \dots, v_{j-1}\}$ satisfying (I1)–(I3), and let $W := \phi(U_j)$, so $|W| = j - 1 \le v - 1$.

- **Case (R1):** $v_j$ has no $E_2$-neighbors in $U_j$.
  - *Subcase (R1a):* $v_j$ has $0$ $E_1$-neighbors in $U_j$. Since $G'$ has more than $v$ non-isolated vertices and $|W| \le v - 1$, pick any non-isolated vertex $z \in V(G') \setminus W$ and set $\phi(v_j) := z$.
  - *Subcase (R1b):* $v_j$ has $1$ $E_1$-neighbor $u \in U_j$. By (I1), $\phi(u)$ is non-isolated in $G'$, so $d_{G'}(\phi(u)) \ge d_0 > (2k+1)v > v - 1 = |W|$. Pick $z \in N_{G'}(\phi(u)) \setminus W$ and set $\phi(v_j) := z$ (non-isolated since $z\phi(u) \in E(G')$).
  - *Subcase (R1c):* $v_j$ has $2$ $E_1$-neighbors $u, w \in U_j$ with $uw \in E_2$. By (I3), $|N_{G'}(\phi(u)) \cap N_{G'}(\phi(w))| = d_{G'}(\phi(u), \phi(w)) \ge v - 2$. Because $G'$ is simple, $\phi(u), \phi(w) \notin N_{G'}(\phi(u)) \cap N_{G'}(\phi(w))$, whereas $\phi(u), \phi(w) \in W$. Hence
    $$|(N_{G'}(\phi(u)) \cap N_{G'}(\phi(w))) \cap W| \le |W \setminus \{\phi(u), \phi(w)\}| = j - 3 \le v - 3.$$
    Thus $(N_{G'}(\phi(u)) \cap N_{G'}(\phi(w))) \setminus W$ is nonempty. Choose $z$ in this set and set $\phi(v_j) := z$.

- **Case (R2):** $v_j$ has $1$ $E_1$-neighbor $y \in U_j$ and $s \in \{0, \dots, k\}$ $E_2$-neighbors $u_1, \dots, u_s \in U_j$ with $u_r y \in E_1$ for all $r$.
  By (I1) and Lemma 1(1), $d_{G'}(\phi(y)) \ge d_0$. By (I2), $\phi(u_r)\phi(y) \in E(G')$ for each $r \in \{1, \dots, s\}$. By Lemma 1(2), each bad set
  $$B_r := \{z \in N_{G'}(\phi(y)) \setminus \{\phi(u_r)\} : d_{G'}(\phi(u_r), z) < v - 2\}$$
  has size $|B_r| \le \varepsilon d_{G'}(\phi(y))$. Because $\phi(y) \in W \setminus N_{G'}(\phi(y))$, we have $|N_{G'}(\phi(y)) \cap W| \le |W \setminus \{\phi(y)\}| = j - 2 \le v - 2$. Therefore,
  $$\Bigl|N_{G'}(\phi(y)) \setminus \Bigl(W \cup \bigcup_{r=1}^s B_r\Bigr)\Bigr| \ge d_{G'}(\phi(y)) - s\varepsilon d_{G'}(\phi(y)) - (v - 2) \ge (1 - k\varepsilon) d_0 - (v - 2) > v - (v - 2) = 2 > 0.$$
  Choose $z$ in this set and set $\phi(v_j) := z$. Since $z \notin W$ and $\phi(u_1), \dots, \phi(u_s) \in W$, we have $z \ne \phi(u_r)$ and $z \notin B_r$, so $d_{G'}(\phi(u_r), z) \ge v - 2$ for all $r \in \{1, \dots, s\}$, while $z \phi(y) \in E(G')$ (and $z$ is non-isolated).

- **Case (R3):** $k \ge 2$, $v_j$ has no $E_1$-neighbors in $U_j$, and $v_j$ has $2$ $E_2$-neighbors $u, w \in U_j$ with $uw \in E_2$.
  By (I3), $d_{G'}(\phi(u), \phi(w)) \ge v - 2 \ge 2 \ge 1$, so we may pick a common neighbor $y \in N_{G'}(\phi(u)) \cap N_{G'}(\phi(w))$ (note $y$ may or may not lie in $W$; it is not assigned to any vertex of $H$). Since $\phi(u) y, \phi(w) y \in E(G')$, $y$ is non-isolated in $G'$ and $d_{G'}(y) \ge d_0$. Define
  $$B_1 := \{z \in N_{G'}(y) \setminus \{\phi(u)\} : d_{G'}(\phi(u), z) < v - 2\}, \qquad B_2 := \{z \in N_{G'}(y) \setminus \{\phi(w)\} : d_{G'}(\phi(w), z) < v - 2\}.$$
  By Lemma 1(2), $|B_1|, |B_2| \le \varepsilon d_{G'}(y)$. Using $k \ge 2$ and $|W| = j - 1 \le v - 1$,
  $$|N_{G'}(y) \setminus (W \cup B_1 \cup B_2)| \ge (1 - 2\varepsilon) d_{G'}(y) - (v - 1) \ge (1 - k\varepsilon) d_0 - (v - 1) > v - (v - 1) = 1 > 0.$$
  Choose $z$ in this set and set $\phi(v_j) := z$. Since $z \in N_{G'}(y)$, $z$ is non-isolated; since $z \notin W$ and $\phi(u), \phi(w) \in W$, $z \notin \{\phi(u), \phi(w)\} \cup B_1 \cup B_2$, giving $d_{G'}(\phi(u), z) \ge v - 2$ and $d_{G'}(\phi(w), z) \ge v - 2$.

At step $j = v$, $\phi$ is an injective graph homomorphism from $(V(H), E_1)$ into $G' \subseteq G$. Since $E(H) \subseteq E_1$, $G$ contains a copy of $H$. $\square$

---

### 4.3 Proofs of Theorem 1 and Corollary 1.1

Recall that a **$2$-tree** on $v \ge 3$ vertices is a graph admitting a vertex ordering $v_1, v_2, \dots, v_v$ such that $v_1 v_2 \in E(T)$ and for every $j \in \{3, \dots, v\}$, $v_j$ has exactly two neighbors $u_j, w_j \in \{v_1, \dots, v_{j-1}\}$ and $u_j w_j \in E(T)$. For completeness, we include a self-contained proof of the standard equivalence between treewidth $\le 2$ and spanning subgraphs of $2$-trees.

**Lemma 2 (Treewidth $\le 2$ implies $2$-tree supergraph).**
*Every graph $H$ on $v \ge 3$ vertices with treewidth at most $2$ is a spanning subgraph of a $2$-tree $T$ on $V(H)$.*

*Proof.* We induct on $v \ge 3$. For $v = 3$, $T = K_3$ is a $2$-tree containing $H$. For $v \ge 4$, choose a tree decomposition $(\mathcal{T}, \{X_t\}_{t \in V(\mathcal{T})})$ of $H$ with $|X_t| \le 3$ for all $t$ minimizing $|V(\mathcal{T})|$. Since $v \ge 4 > 3$, $|V(\mathcal{T})| \ge 2$. By minimality, no bag is a subset of an adjacent bag (contracting such an edge would yield a smaller width-$\le 2$ tree decomposition). Let $s$ be a leaf of $\mathcal{T}$ with unique neighbor $t$. Then $X_s \setminus X_t \ne \emptyset$; pick $x \in X_s \setminus X_t$. By the running-intersection property, $X_s$ is the unique bag containing $x$, so $N_H(x) \subseteq X_s \setminus \{x\}$ has size at most $2$.

Form $H'$ on $V(H) \setminus \{x\}$ by deleting $x$ and, if $N_H(x) = \{u, w\}$ has size $2$, adding the edge $uw$. Replacing $X_s$ by $X_s \setminus \{x\}$ in $(\mathcal{T}, \{X_t\})$ leaves a valid tree decomposition of $H'$ of width at most $2$ (the added edge $uw$, if any, is covered by $X_s \setminus \{x\}$). By the induction hypothesis, $H'$ is a spanning subgraph of a $2$-tree $T'$ on $V(H) \setminus \{x\}$. Now form $T$ from $T'$ by adding $x$ adjacent to:
- $u$ and $w$ if $N_H(x) = \{u, w\}$ (note $uw \in E(H') \subseteq E(T')$);
- $u$ and any neighbor $w$ of $u$ in $T'$ if $N_H(x) = \{u\}$ (exists since $T'$ is a $2$-tree on $\ge 3$ vertices);
- the two endpoints of any edge $uw \in E(T')$ if $N_H(x) = \emptyset$.

Then $T$ is a $2$-tree on $V(H)$ containing $H$ as a spanning subgraph. $\square$

*Proof of Theorem 1.* If $v = 1$, $\mathrm{ex}(n, K_1) = 0 \le \sqrt{5}\, n^{3/2}$ for all $n \ge 1$. If $v = 2$, $\mathrm{ex}(n, H) = 0 \le \sqrt{10}\, n^{3/2}$ for all $n \ge 1$. Now let $v \ge 3$ and fix a proper $2$-coloring $c : V(H) \to \{0, 1\}$. By Lemma 2, $H$ is a spanning subgraph of a $2$-tree $T$ on $V(H)$ with construction ordering $v_1, \dots, v_v$. Partition $E(T) = E_1 \sqcup E_2$ into bichromatic edges $E_1$ (which contains $E(H)$) and monochromatic edges $E_2$. For each $j \in \{3, \dots, v\}$, $v_j$ has back-neighbors $u_j, w_j \in U_j$ with $u_j w_j \in E(T)$:
- if $c(u_j) = c(w_j) \ne c(v_j)$, then $u_j w_j \in E_2$ and $v_j u_j, v_j w_j \in E_1$, satisfying **(R1)**;
- if $c(u_j) = c(w_j) = c(v_j)$, then $u_j w_j, v_j u_j, v_j w_j \in E_2$, satisfying **(R3)**;
- if $c(u_j) \ne c(w_j)$, without loss of generality $c(v_j) = c(u_j) \ne c(w_j)$, so $v_j w_j \in E_1$, $v_j u_j \in E_2$, and $u_j w_j \in E_1$, satisfying **(R2)** with $s = 1 \le 2$.

Thus $H$ is $(2, 2)$-codegree-constructible. Theorem 2 with $k = 2$ gives $\mathrm{ex}(n, H) \le \sqrt{5v}\, n^{3/2}$ for all $n \ge 1$. $\square$

*Proof of Corollary 1.1.* For $v = 1$, $\mathrm{ex}(n, K_1) = 0 \le \sqrt{3}\, n^{3/2}$. Let $v \ge 2$ and fix a proper $2$-coloring $c : V(H) \to \{0, 1\}$. We show $H$ is $(2, 1)$-codegree-constructible.

Decompose $H$ into its blocks (maximal $2$-connected subgraphs, bridges $K_2$, and isolated vertices $K_1$). Consider any $2$-connected block $B$ on $m \ge 3$ vertices: since $B$ is bipartite and $2$-connected, $B$ has no triangles, so $m \ge 4$. In an outerplane embedding of $B$, all vertices lie on the outer Hamiltonian cycle and every bounded face $F$ is bounded by an even cycle $C_F$ whose edges all belong to $E(B)$ (hence are bichromatic). Triangulating each bounded face $F$ by a fan from a chosen vertex $a_F \in V(C_F)$ yields a maximal outerplanar graph $T_B$ on $V(B)$ whose triangles all have the form $\{a_F, x, y\}$ with $xy \in E(C_F) \subseteq E(B)$. Because $c(x) \ne c(y)$, **no triangle of $T_B$ is monochromatic**.

Moreover, every maximal outerplanar graph $T_B$ is a $2$-tree whose weak dual is a tree, and rooting this dual tree at any triangle containing a prescribed edge $xy \in E(B)$ yields a $2$-tree construction ordering of $T_B$ beginning with $x, y$. Because no triangle of $T_B$ is monochromatic, every subsequent vertex of $T_B$ satisfies either **(R1)** or **(R2)** with $s = 1$ (rule **(R3)** is never used).

Order the blocks $B_1, \dots, B_q$ of $H$ by a breadth-first traversal of the block-cut forest (processing a component with an edge first, if one exists; if $E(H) = \emptyset$, take $v_1 v_2 \in E_1 \cup E_2$ arbitrarily and append $v_3, \dots, v_v$ via **(R1)** with $0$ neighbors).
- For $B_1$: if $B_1 = K_2$, start with its two vertices; if $|V(B_1)| \ge 4$, use the fan triangulation $T_{B_1}$ starting with any edge of $B_1$.
- For each subsequent block $B_r$ ($r \ge 2$):
  - If $B_r$ meets the previously placed vertices at a cut-vertex $x$: if $B_r = xy$ is a bridge, append $y$ via **(R1)** with single $E_1$-neighbor $x$; if $|V(B_r)| \ge 4$, choose an edge $xy \in E(B_r)$ incident to $x$, take a $2$-tree ordering of $T_{B_r}$ starting with $x, y$, append $y$ via **(R1)** with single $E_1$-neighbor $x$, and append the remaining vertices of $T_{B_r}$ via **(R1)** and **(R2)** ($s = 1$).
  - If $B_r$ starts a new connected component: if $B_r = \{x\}$, append $x$ via **(R1)** ($0$ neighbors); if $B_r = xy$, append $x$ via **(R1)** ($0$ neighbors) and $y$ via **(R1)** ($1$ $E_1$-neighbor $x$); if $|V(B_r)| \ge 4$, pick an edge $xy \in E(B_r)$, append $x$ via **(R1)** ($0$ neighbors), $y$ via **(R1)** ($1$ $E_1$-neighbor $x$), and the remaining vertices of $T_{B_r}$ in a $2$-tree ordering starting with $x, y$ via **(R1)** and **(R2)** ($s = 1$).

This yields a $(2, 1)$-codegree-constructible presentation of $H$. Applying Theorem 2 with $k = 1$ gives $\mathrm{ex}(n, H) \le \sqrt{3v}\, n^{3/2}$ for all $n \ge 1$. $\square$

*(Application to Füredi's universal graph $U^+(s, 2, t)$: For $s \ge 2, t \ge 1$, take $v_1 = y$ (the hub), $v_2 = x_1$ with $y x_1 \in E_1$; for $j = 2, \dots, s$, add $x_j$ via (R2) with $E_1$-neighbor $y$ and $E_2$-neighbors $\{x_1, \dots, x_{j-1}\}$ (at most $k = s - 1$); then add all $t \binom{s}{2}$ pair-vertices via (R1). Theorem 2 yields $\mathrm{ex}(n, U^+(s, 2, t)) \le \sqrt{(2s - 1) v}\, n^{3/2}$ for all $n \ge 1$, matching Füredi's $O(s^{3/2} n^{3/2})$ dependence for $U^+(s, 2, 1)$ where $v = 1 + s + \binom{s}{2}$.)*

---

### 4.4 Proof of Theorem 3 (Strict Separation)

#### Construction of the $60$-vertex graph $G_{\mathrm{2c}}$
We construct $G_{\mathrm{2c}}$ with bipartition $(A, B)$ ($|A| = 19$, $|B| = 41$, $|E(G_{\mathrm{2c}})| = 99$) in three stages:

1. **Core $H^*$ ($14$ vertices, $21$ edges):** Take a $6$-vertex path $a_1 - b_1 - a_2 - b_2 - a_3 - b_3$ with $a_1, a_2, a_3 \in A$ and $b_1, b_2, b_3 \in B$. Add:
   - $u_1, u_2 \in B$ adjacent to $\{a_1, a_2\}$, and $u_3, u_4 \in B$ adjacent to $\{a_2, a_3\}$;
   - $v_1, v_2 \in A$ adjacent to $\{b_1, b_2\}$, and $v_3, v_4 \in A$ adjacent to $\{b_2, b_3\}$.
2. **Two $K_{2,3}$ edge-attachments ($6$ new vertices, $10$ new edges):** For each $i \in \{1, 2\}$, add a vertex $b'_i \in B$ adjacent to $a_1$, and two vertices $x_{i,1}, x_{i,2} \in A$ each adjacent to $\{u_i, b'_i\}$. (Thus $u_i$ and $b'_i$ have three common neighbors: $a_1, x_{i,1}, x_{i,2}$.)
3. **Four $S_3$ edge-attachments ($40$ new vertices, $68$ new edges):** For each $i \in \{1, 2\}$ and $j \in \{1, 2\}$, write $x = x_{i,j}$ and add $10$ new vertices:
   - $w_1, w_2 \in A$, with $w_1$ adjacent to $u_i$;
   - $p_1, p_2 \in B$ adjacent to $\{x, w_1\}$ (so $x, w_1$ have three common neighbors: $u_i, p_1, p_2$);
   - $q_1, q_2, q_3 \in B$ adjacent to $\{w_1, w_2\}$;
   - $r_1, r_2, r_3 \in B$ adjacent to $\{x, w_2\}$.

**Properties of $G_{\mathrm{2c}}$:**
- *Bipartite:* Every edge joins a vertex of $A$ ($19$ vertices) to a vertex of $B$ ($41$ vertices).
- *Treewidth $2$ (hence series-parallel and planar):* Eliminating vertices of degree $2$ while adding a fill edge between their two neighbors reduces $G_{\mathrm{2c}}$ completely: (i) for each $S_3$-attachment on $(x, u_i)$, eliminate $p_1, p_2$ (fill $xw_1$), $q_1, q_2, q_3$ (fill $w_1 w_2$), $r_1, r_2, r_3$ (fill $x w_2$), then $w_2$ (degree $2$, neighbors $x, w_1$), then $w_1$ (degree $2$, neighbors $x, u_i$, already an edge); (ii) for $i = 1, 2$, eliminate $x_{i,1}, x_{i,2}$ (fill $u_i b'_i$), then $b'_i$ (degree $2$, neighbors $a_1, u_i$, already an edge); (iii) in $H^*$, eliminate $u_1, u_2$ (fill $a_1 a_2$), $u_3, u_4$ (fill $a_2 a_3$), $v_1, v_2$ (fill $b_1 b_2$), $v_3, v_4$ (fill $b_2 b_3$), leaving the square of the $6$-vertex path $P_6^2$, a $2$-tree of four triangles. Thus $\mathrm{tw}(G_{\mathrm{2c}}) \le 2$ (and $= 2$ since $G_{\mathrm{2c}}$ has cycles), so $G_{\mathrm{2c}}$ is $K_4$-minor-free and planar.
- *$2$-connected:* $H^*$ is $2$-connected (each consecutive pair along $a_1 - b_1 - a_2 - b_2 - a_3 - b_3$ lies in a $C_4$ with multiple internally disjoint paths), and each stage-2 and stage-3 attachment is a $2$-connected graph attached along an existing edge ($a_1 u_i$ or $x_{i,j} u_i$).

#### Obstruction 1: Not a subgraph of any $2$-star-flip graph (Wang–Yang)

Let $F$ be any $2$-star-flip graph ([arXiv:2607.28295](https://arxiv.org/abs/2607.28295), Definition 1.3) with seed tree $R = F_0 \subset F_1 \subset \dots \subset F_m = F$ and live-tree families $\mathcal{T}_0, \dots, \mathcal{T}_m$, where at step $t \in \{1, \dots, m\}$, $x_t$ duplicates $c_t \in V(T_t)$ on a live tree $T_t \in \mathcal{T}_{t-1}$ with $1 \le d_{T_t}(c_t) \le 2$, and $N_{F_t}(x_t) = N_{T_t}(c_t)$. Define $\mathrm{birth}(v) := 0$ for $v \in V(R)$ and $\mathrm{birth}(x_t) := t$ for $t \ge 1$. Define $\pi : V(F) \to V(R)$ recursively by $\pi(v) := v$ for $v \in V(R)$ and $\pi(x_t) := \pi(c_t)$.

**Lemma S0.** *$\pi : F \to R$ is a graph homomorphism, and for every $t \ge 0$ and every live tree $T \in \mathcal{T}_t$, the restriction $\pi|_T$ is injective.*

*Proof.* Induction on $t$. For $t = 0$, $\pi|_R = \mathrm{id}_R$. At step $t$, $x_t$ is joined only to $a \in N_{T_t}(c_t)$; since $c_t a \in E(F_{t-1})$, induction gives $\pi(x_t)\pi(a) = \pi(c_t)\pi(a) \in E(R)$. Each new live tree is a subtree of $T^{x_t}$ for some $T \in \mathcal{T}_{t-1}$ containing $c_t$; since $\pi|_{T^{x_t}}$ agrees with $\pi|_T$ on $V(T) \setminus \{c_t\}$ and sends $x_t$ to $\pi(c_t)$, injectivity of $\pi|_T$ implies injectivity of $\pi|_{T^{x_t}}$ and all its subtrees. $\square$

**Lemma S1 (Common-neighbor rigidity).** *If distinct vertices $u, v \in V(F)$ have at least $3$ common neighbors in $F$, then $\pi(u) \ne \pi(v)$, $\mathrm{dist}_R(\pi(u), \pi(v)) = 2$, and every common neighbor $z$ of $u$ and $v$ in $F$ maps to the unique common neighbor $\mathrm{mid}_R(\pi(u), \pi(v))$ of $\pi(u)$ and $\pi(v)$ in $R$.*

*Proof.* Suppose for contradiction that $\pi(u) = \pi(v)$. Since $\pi|_{V(R)} = \mathrm{id}_R$, $u$ and $v$ cannot both lie in $V(R)$. Without loss of generality, $\mathrm{birth}(u) \le \mathrm{birth}(v) =: s \ge 1$, so $u \in V(F_{s-1})$. For any common neighbor $z$ of $u$ and $v$ in $F$: if $\mathrm{birth}(z) = t > s$, then $\{u, v\} \subseteq N_{F_t}(x_t) = N_{T_t}(c_t) \subseteq V(T_t)$, contradicting injectivity of $\pi|_{T_t}$ (Lemma S0). Since $z \ne v = x_s$, we must have $\mathrm{birth}(z) < s$, hence $z \in N_{F_s}(v) = N_{T_s}(c_s)$. Because $|N_{T_s}(c_s)| \le 2$, $u$ and $v$ have at most $2$ common neighbors in $F$, contradiction. Thus $\pi(u) \ne \pi(v)$. Since $\pi$ is a homomorphism to the tree $R$, every common neighbor $z$ of $u$ and $v$ satisfies $\pi(z) \in N_R(\pi(u)) \cap N_R(\pi(v))$; in a tree, two distinct vertices have at most one common neighbor, yielding the claim. $\square$

**Lemma S2 (Non-seed neighborhood $\pi$-image bound).** *For every $y \in V(F) \setminus V(R)$, $|\pi(N_F(y))| \le 2$.*

*Proof.* Write $y = x_t$ ($t \ge 1$) and $P := \pi(N_{F_t}(y)) = \pi(N_{T_t}(c_t))$, so $|P| \le 2$. We show by induction on $j \ge t$ that $\pi(N_{F_j}(y)) \subseteq P$. The base $j = t$ holds by definition. For $j > t$, if $x_j y \in E(F_j)$, then $y \in N_{T_j}(c_j)$, so $c_j \in N_{F_{j-1}}(y)$, and by induction $\pi(x_j) = \pi(c_j) \in \pi(N_{F_{j-1}}(y)) \subseteq P$. $\square$

**Lemma S3 (Non-seed distance-$2$ neighborhood bound).** *Let $u \in V(F)$ and $\beta \in N_R(\pi(u))$. Suppose $u \beta \notin E(F)$ (where $\beta$ denotes the seed vertex $\beta \in V(R) \subseteq V(F)$). Then there exists $Q \subseteq N_R(\beta)$ with $|Q| \le 2$ such that for every $z \in N_F(u) \cap \pi^{-1}(\beta)$, we have $\pi(N_F(z)) \subseteq Q$.*

*Proof.* If $u \in V(R)$, then $u = \pi(u)$ is adjacent to $\beta$ in $R \subseteq F$, contradiction; hence $u = x_s$ for some $s \ge 1$. By Lemma S0, $\pi|_{T_s}$ is injective, so $|N_{F_s}(u) \cap \pi^{-1}(\beta)| = |N_{T_s}(c_s) \cap \pi^{-1}(\beta)| \le 1$.
- If $N_{F_s}(u) \cap \pi^{-1}(\beta) = \emptyset$, induction on $j \ge s$ shows $N_{F_j}(u) \cap \pi^{-1}(\beta) = \emptyset$ (any $x_j \in \pi^{-1}(\beta)$ joined to $u$ would duplicate some $c_j \in N_{F_{j-1}}(u) \cap \pi^{-1}(\beta)$), so the claim holds vacuously.
- Otherwise, $N_{F_s}(u) \cap \pi^{-1}(\beta) = \{z_0\}$. Since $u \beta \notin E(F)$, $z_0 \ne \beta$; because $\pi(z_0) = \beta$ and $\pi|_{V(R)} = \mathrm{id}_R$, we have $z_0 \notin V(R)$. By Lemma S2, $Q := \pi(N_F(z_0))$ satisfies $|Q| \le 2$. We prove by induction on $j \ge s$ that every $z \in N_{F_j}(u) \cap \pi^{-1}(\beta)$ satisfies $\pi(N_{F_j}(z)) \subseteq Q$. The base $j = s$ holds since $z = z_0$. For $j > s$, let $z \in N_{F_j}(u) \cap \pi^{-1}(\beta)$:
  1. If $z \ne x_j$, then $z \in N_{F_{j-1}}(u) \cap \pi^{-1}(\beta)$, so $\pi(N_{F_{j-1}}(z)) \subseteq Q$ by induction; if $x_j z \in E(F_j)$, then $z \in N_{T_j}(c_j)$ gives $c_j \in N_{F_{j-1}}(z)$ and hence $\pi(x_j) = \pi(c_j) \in Q$.
  2. If $z = x_j$, then $u \in N_{T_j}(c_j)$ gives $c_j \in N_{F_{j-1}}(u) \cap \pi^{-1}(\beta)$, so $\pi(N_{F_j}(x_j)) = \pi(N_{T_j}(c_j)) \subseteq \pi(N_{F_{j-1}}(c_j)) \subseteq Q$ by induction.

Setting $j = m$ proves Lemma S3. $\square$

*Proof that $G_{\mathrm{2c}} \not\subseteq F$:* Suppose for contradiction that $G_{\mathrm{2c}} \subseteq F$ for some $2$-star-flip graph $F$ with seed tree $R$ and map $\pi : F \to R$.
1. In $G_{\mathrm{2c}}$, $a_1$ and $a_2$ share three common neighbors $b_1, u_1, u_2$. By Lemma S1, $\pi(b_1) = \pi(u_1) = \pi(u_2) =: \beta \in V(R)$.
2. Since $u_1 \ne u_2$, at most one equals the seed vertex $\beta \in V(R)$. Choose $i \in \{1, 2\}$ with $u_i \ne \beta$; then $u_i \notin V(R)$ and $t := \mathrm{birth}(u_i) \ge 1$.
3. In $G_{\mathrm{2c}}$, $u_i$ and $b'_i$ share three common neighbors $a_1, x_{i,1}, x_{i,2}$. By Lemma S1, $\pi(a_1) = \pi(x_{i,1}) = \pi(x_{i,2}) =: \alpha \in N_R(\beta)$.
4. At step $t$, $u_i$'s earlier neighbors lie in $N_{T_t}(c_t)$, on which $\pi$ is injective (Lemma S0). Hence at most one of $\{x_{i,1}, x_{i,2}\}$ has birth time $< t$. Since neither equals $u_i$, choose $j \in \{1, 2\}$ with $s := \mathrm{birth}(x_{i,j}) > t \ge 1$, and set $u := x_{i,j}$.
5. Because $s > t$ and $u u_i \in E(F)$, we have $u_i \in N_{T_s}(c_s)$. Since $\pi|_{T_s}$ is injective, $\pi(u_i) = \beta$, and $u_i \ne \beta$, we have $\beta \notin N_{T_s}(c_s)$, so $u \beta \notin E(F_s)$. As $\mathrm{birth}(\beta) = 0 < s$, no later step joins $u$ to $\beta$; hence $u \beta \notin E(F)$.
6. In the $S_3$-attachment on $(u, u_i)$ (with vertices $u, w_1, w_2$):
   - $\{u, w_1\}$ has three common neighbors $\{u_i, p_1, p_2\}$, so by Lemma S1, $\pi(u) \ne \pi(w_1)$ and $\mathrm{mid}_R(\pi(u), \pi(w_1)) = \pi(u_i) = \beta$;
   - $\{w_1, w_2\}$ has three common neighbors $\{q_1, q_2, q_3\}$, so $\mathrm{dist}_R(\pi(w_1), \pi(w_2)) = 2$;
   - $\{u, w_2\}$ has three common neighbors $\{r_1, r_2, r_3\}$, so $\mathrm{dist}_R(\pi(u), \pi(w_2)) = 2$ and $\pi(r_1) = \mathrm{mid}_R(\pi(u), \pi(w_2)) =: \gamma$.
   If $\gamma \ne \beta$, then in the tree $R$, the distinct neighbors $\beta, \gamma$ of $\pi(u)$ lie in distinct components of $R - \pi(u)$, so $\pi(w_1) - \beta - \pi(u) - \gamma - \pi(w_2)$ is a simple path of length $4$, contradicting $\mathrm{dist}_R(\pi(w_1), \pi(w_2)) = 2$. Thus $\gamma = \beta$, so $\pi(r_1) = \beta$, and $\pi(u), \pi(w_1), \pi(w_2)$ are three pairwise distinct vertices in $N_R(\beta)$.
7. Applying Lemma S3 to $u$ and $\beta$ (using $u \beta \notin E(F)$) yields $Q \subseteq N_R(\beta)$ with $|Q| \le 2$ such that $\pi(N_F(z)) \subseteq Q$ for every $z \in N_F(u) \cap \pi^{-1}(\beta)$. Both $u_i$ and $r_1$ lie in $N_F(u) \cap \pi^{-1}(\beta)$, with $u, w_1 \in N_F(u_i)$ and $w_2 \in N_F(r_1)$, forcing $\{\pi(u), \pi(w_1), \pi(w_2)\} \subseteq Q$, contradicting $|Q| \le 2$. $\square$

#### Obstruction 2: Not a subgraph of any tree-degenerate graph ($r \le 2$) or $(2,t)$-blownup tree
Let $F$ be any tree-degenerate graph ([arXiv:2201.10699](https://arxiv.org/abs/2201.10699), Definition 1.8) with blocks $B_0, B_1, \dots, B_m$, parent indices $\gamma(i) < i$ ($i \ge 1$), and parent sets $P(B_i) \subseteq B_{\gamma(i)}$ of size $|P(B_i)| \le 2$ (this includes every $(2,t)$-blownup tree of [arXiv:1904.07219](https://arxiv.org/abs/1904.07219), Definition 1.8).

If $x \in B_i$ and $y \in B_j$ belong to **distinct** blocks ($i \ne j$), any common neighbor $z \in B_k$ of $x$ and $y$ requires $i - k - j$ to be a $2$-path in the block-parent tree $\mathcal{B}$, so $k$ is unique. Depending on whether $k$ is the common parent of $i, j$ or the intermediate block on a grandparent-grandchild path, every common neighbor $z \in B_k$ lies in $P(B_i) \cap P(B_j)$, $P(B_j)$, or $P(B_i)$, each of size at most $2$. Hence **any two vertices with at least $3$ common neighbors in $F$ must belong to the same block**.

Suppose $H^* \subseteq G_{\mathrm{2c}} \subseteq F$. In $H^*$, $\{a_1, a_2\}$ share $\{b_1, u_1, u_2\}$ and $\{a_2, a_3\}$ share $\{b_2, u_3, u_4\}$, so $\{a_1, a_2, a_3\} \subseteq B_p$ for some block $B_p$. Similarly, $\{b_1, b_2\}$ share $\{a_2, v_1, v_2\}$ and $\{b_2, b_3\}$ share $\{a_3, v_3, v_4\}$, so $\{b_1, b_2, b_3\} \subseteq B_q$ for some block $B_q$. Because $a_1 b_1 \in E(H^*)$ and blocks are independent sets, $p \ne q$ and $\{p, q\}$ is an edge of $\mathcal{B}$.
- If $p = \gamma(q)$, then $P(B_q) \supseteq N_{H^*}(B_q) \cap B_p \supseteq \{a_1, a_2, a_3\}$, contradicting $|P(B_q)| \le 2$.
- If $q = \gamma(p)$, then $P(B_p) \supseteq N_{H^*}(B_p) \cap B_q \supseteq \{b_1, b_2, b_3\}$, contradicting $|P(B_p)| \le 2$.

Thus $G_{\mathrm{2c}} \not\subseteq F$. $\square$

#### Obstruction 3: Complexity strictly greater than $2$ (and arbitrarily large complexity)
For any graph $H$, let $\mathrm{peel}(H)$ be the induced subgraph obtained by deleting all vertices of degree at most $2$ in $H$ simultaneously.

**Lemma C (Complexity lower bound).** *If $H$ is a subgraph of a complete $2$-degenerate bipartite graph $F$ of complexity $s \ge 0$ ([arXiv:1904.07219](https://arxiv.org/abs/1904.07219), Definition 1.4), then $|V(\mathrm{peel}^s(H))| \le 4$.*

*Proof.* Induction on $s$. For $s = 0$, $F = K_{2,2}$ has $4$ vertices. For $s \ge 1$, every vertex in the top level $L_s$ of $F$ has degree $2$ in $F$, hence degree at most $2$ in $H$, so every vertex of $H$ lying in $L_s$ is deleted in $\mathrm{peel}(H)$. Thus $\mathrm{peel}(H)$ is a subgraph of $F - L_s$, which has complexity $s - 1$, and induction yields $|V(\mathrm{peel}^s(H))| = |V(\mathrm{peel}^{s-1}(\mathrm{peel}(H)))| \le 4$. $\square$

In $G_{\mathrm{2c}}$, the vertices of degree at most $2$ are $u_3, u_4, v_1, v_2, v_3, v_4$ (6 vertices in $H^*$) and all $32$ degree-$2$ vertices $p, q, r$ from the four $S_3$-attachments ($38$ vertices in total). Removing them leaves $\mathrm{peel}^1(G_{\mathrm{2c}})$ on the remaining $22$ vertices: $a_1, a_2, a_3, b_1, b_2, b_3, u_1, u_2, b'_1, b'_2$ together with $x_{i,j}, w_{1,i,j}, w_{2,i,j}$ ($i, j \in \{1, 2\}$). Inside $\mathrm{peel}^1(G_{\mathrm{2c}})$, the vertices $a_1$ (degree $5$: $b_1, u_1, u_2, b'_1, b'_2$), $a_2$ (degree $4$: $b_1, b_2, u_1, u_2$), $u_1$ (degree $6$: $a_1, a_2, x_{1,1}, x_{1,2}, w_{1,1,1}, w_{1,1,2}$), $u_2$ (degree $6$), $b'_1$ (degree $3$: $a_1, x_{1,1}, x_{1,2}$), and $b'_2$ (degree $3$: $a_1, x_{2,1}, x_{2,2}$) all have degree at least $3$, while all other $16$ vertices have degree at most $2$. Hence $|V(\mathrm{peel}^2(G_{\mathrm{2c}}))| = 6 > 4$, so by Lemma C, $G_{\mathrm{2c}}$ has complexity strictly greater than $2$.

Similarly, for any $s \ge 1$, the complete $4$-ary tree $T_{4, s+1}$ of depth $s + 1$ has all internal vertices of degree at least $4$ and all leaves of degree $1$. Each application of $\mathrm{peel}$ strips exactly the outermost layer of leaves, so $\mathrm{peel}^s(T_{4, s+1}) = K_{1, 4}$, which has $5 > 4$ vertices; by Lemma C, $T_{4, s+1}$ has complexity strictly greater than $s$. $\square$

#### Obstructions 4 and 5: Non-chordal-bipartite and unbounded degrees on both sides
- The $6$-vertex set $\{x_{1,1}, p_{1,1,1}, w_{1,1,1}, q_{1,1,1}, w_{2,1,1}, r_{1,1,1}\}$ induces a $6$-cycle in $G_{\mathrm{2c}}$, so $G_{\mathrm{2c}}$ is not chordal bipartite.
- In $G_{\mathrm{2c}}$, $15$ vertices of $A$ (namely $a_1, a_2, a_3$, all four $x_{i,j}$, all four $w_{1,i,j}$, and all four $w_{2,i,j}$) and $7$ vertices of $B$ (namely $b_1, b_2, b_3, u_1, u_2, b'_1, b'_2$) have degree at least $3$, so neither bipartition class has all but one vertex of degree at most $2$. $\square$

---

## 5. Computational Verification

All proofs in Section 4 are complete by hand. As independent sanity checks, two separately written Python scripts (`verify_primary.py`, pure Python standard library with bitmasks and `fractions.Fraction`; and `verify_independent.py`, using NetworkX and NumPy matrix squaring $A^2$) verify:
1. All exact rational inequalities in Lemma 1, Theorem 1, Corollary 1.1, and Theorem 2 (for $k = 1, \dots, 20$, $v = 1, \dots, 50$, small $n < v$, and small $v \in \{1, 2, 3\}$), together with a planted-mutation negative control showing $C^2 = 4$ (for $k = 2$) and $C^2 = 2$ (for $k = 1$) fail the joint margin inequality.
2. End-to-end execution of Lemma 1 deletion + greedy embedding on dense host graphs (positive controls: $C_6$, $K_{2,3}$, $S_3$ forcing rule (R3), $U^+(4,2,1)$ for Theorem 2 with $k=3$, plus an adversarial non-uniform $255$-vertex graph where both Rule 1 ($m_1 = 21$) and Rule 2 ($m_2 = 96$) fire and leave $21028$ edges embedding $C_6$); and negative controls ($C_4$-free $\mathrm{PG}(2, 5)$ and $\mathrm{PG}(2, 7)$ exhausting to $e(G') = 0$; $K_{3,3}, Q_3, K_4$ rejected by treewidth-$\le 2$ recognizers).
3. All structural properties of the $60$-vertex graph $G_{\mathrm{2c}}$ (exact vertex/edge counts, bipartition $(19, 41)$, $2$-connectivity, planarity, width-$2$ tree decomposition verified directly against all three axioms across $58$ bags as well as by simplicial elimination, $\mathrm{peel}^2$ size $6 > 4$, induced $C_6$, $\sim_3$ components, and all Lemma S1/S3 common-neighbor witnesses), plus a positive simulation of $H^*$ as a $2$-star-flip graph verifying Lemmas S0–S3.
4. Fan triangulation with zero monochromatic triangles across $100$ random $2$-connected bipartite outerplanar graphs.

## 6. Limits and Credits

- **What is not ours:** The original problem #113 (Erdős–Simonovits); the disproofs of both directions (Janzer [arXiv:2109.06110](https://arxiv.org/abs/2109.06110); OpenAI [Ten Advances, Ch. 10](https://cdn.openai.com/pdf/ten-proofs-oai.pdf)); the Füredi / Alon–Krivelevich–Sudakov, Grzesik–Janzer–Nagy, Jiang–Longbrake, Gao–Janzer–Liu–Xu, Dong–Gao–Liu, Jin–Longbrake–Yepremyan, Wang–Yang, and chordal-bipartite (`23kttv`) results; the two-rule edge-pruning paradigm of [arXiv:2303.13380](https://arxiv.org/abs/2303.13380) Lemma 2.6; and the standard treewidth-$\le 2$ / $2$-tree / outerplanar characterizations.
- **What is ours:** The Codegree-Rich Subgraph Lemma with fractional neighborhood retention (Lemma 1); the $(2, k)$-codegree-constructible framework and sharp all-$n$ bound $\sqrt{(2k+1)v}\,n^{3/2}$ (Theorem 2); the all-$n$ optimal-$\sqrt{v}$ bounds $\sqrt{5v}\,n^{3/2}$ for all bipartite graphs of treewidth at most $2$ (Theorem 1) and $\sqrt{3v}\,n^{3/2}$ for all bipartite outerplanar graphs (Corollary 1.1); the $2$-star-flip structural obstructions (Lemmas S0–S3), complexity peeling bound (Lemma C), and explicit $60$-vertex $2$-connected planar separation graph $G_{\mathrm{2c}}$ (Theorem 3).
- **Limits:** Problem #113 itself was already disproved in both directions. Our method relies on $r - 1 = 1$ (so single-vertex bad sets intersect linearly inside $N_{G'}(y)$) and does not directly extend to bipartite graphs of treewidth $r \ge 3$ with exponent $2 - 1/r$, nor does it address non-$2$-degenerate graphs (every graph of treewidth $\le 2$ is $2$-degenerate). Improving the absolute constants $\sqrt{5}$ and $\sqrt{3}$ toward $\frac{1}{2}$ remains open.
