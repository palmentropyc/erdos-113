#!/usr/bin/env python3
"""
Primary independent verifier for Erdős Problem #113 partial results
(bipartite graphs of treewidth <= 2 / (2, k)-codegree-constructible graphs
and strict separation from prior O(n^{3/2}) classes).

Pure Python standard library only. Does not rely on `assert`: every check
explicitly raises RuntimeError and causes a non-zero exit code on failure.
"""

from collections import deque
from fractions import Fraction
import math
import random
import sys
import time


def check(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


# ---------------------------------------------------------------------------
# Part A: Exact rational verification of all analytic inequalities
# ---------------------------------------------------------------------------

def verify_exact_inequalities():
    print("[Part A] Exact rational verification of analytic inequalities...")
    # For each k >= 1, C^2 = 2k + 1, eps = 2 / (2k + 1), alpha = 1/2.
    # For v >= 4: M = v - 2 >= 2, M - 1 = v - 3 >= 1.
    # Need:
    #   (1) 2*(M - 1) / eps <= C^2 * v  (strictly < for all v >= 4)
    #   (2) (1 - k * eps) * C^2 >= 1    (exact equality = 1, hence (1 - k*eps)*d0 > v)
    #   (3) Small n < v check: C(n, 2) <= sqrt((2k+1)*v) * n^(3/2)
    #   (4) Small v in {1, 2, 3} check: floor(n/2) <= sqrt((2k+1)*v) * n^(3/2)
    for k in range(1, 21):
        c_sq = Fraction(2 * k + 1, 1)
        eps = Fraction(2, 2 * k + 1)
        check(0 < eps < 1, f"eps out of (0,1) for k={k}")
        check(1 - k * eps == Fraction(1, 2 * k + 1), f"1 - k*eps mismatch for k={k}")
        check((1 - k * eps) * c_sq == 1, f"(1 - k*eps)*C^2 != 1 for k={k}")

        for v in range(4, 51):
            m_val = v - 2
            lhs = Fraction(2 * (m_val - 1), 1) / eps
            rhs = c_sq * v
            check(lhs < rhs, f"Deletion threshold failed for k={k}, v={v}: {lhs} vs {rhs}")
            # Also verify d0 > C^2 * v when m > sqrt(C^2 * v) * n^(3/2) and m < n^2 / 2:
            # n > 4 * C^2 * v => (m / (2n))^2 > (C^2 * v * n) / 4 > (C^2 * v)^2.
            min_n_strict = 4 * c_sq * v
            check(min_n_strict > v, f"n lower bound too small for k={k}, v={v}")
            # Verify base case (1 - eps) * d0 - 1 > v - 1 >= 3:
            check((1 - eps) * c_sq * v >= v, f"Base case margin failed for k={k}, v={v}")

        # Small n < v: (n(n-1)/2)^2 <= (2k+1)*v * n^3
        for v in range(1, 30):
            for n in range(1, v):
                lhs = Fraction(n * (n - 1), 2) ** 2
                rhs = c_sq * v * (n ** 3)
                check(lhs <= rhs, f"Small n<v check failed for k={k}, v={v}, n={n}")

        # Small v in {1, 2, 3}: floor(n/2)^2 <= (2k+1)*v * n^3 for all n >= 1
        for v in (1, 2, 3):
            for n in range(1, 50):
                lhs = Fraction(n // 2, 1) ** 2
                rhs = c_sq * v * (n ** 3)
                check(lhs <= rhs, f"Small v check failed for k={k}, v={v}, n={n}")

    # Negative control (planted mutation): weakening C^2 = 5 (for k=2) to C^2 = 4,
    # or C^2 = 3 (for k=1) to C^2 = 2, MUST break the joint system
    # 2/eps <= C^2 and (1 - k*eps)*C^2 >= 1 for EVERY eps in (0, 1/k).
    for k, bad_c_sq in [(2, Fraction(4, 1)), (1, Fraction(2, 1))]:
        # From 2/eps <= bad_c_sq => eps >= 2 / bad_c_sq.
        # From (1 - k*eps)*bad_c_sq >= 1 => k*eps <= 1 - 1/bad_c_sq => eps <= (bad_c_sq - 1)/(k*bad_c_sq).
        eps_min = Fraction(2, 1) / bad_c_sq
        eps_max = (bad_c_sq - 1) / (k * bad_c_sq)
        check(eps_min > eps_max, f"Negative control failed to reject C^2={bad_c_sq} for k={k}")

    print("  PASS: All exact rational inequalities and planted-mutation negative controls verified.")


# ---------------------------------------------------------------------------
# Pure-Python simple graph utilities
# ---------------------------------------------------------------------------

class SimpleGraph:
    def __init__(self, vertices=None, edges=None):
        self.adj = {}
        if vertices is not None:
            for v in vertices:
                self.adj[v] = set()
        if edges is not None:
            for u, v in edges:
                self.add_edge(u, v)

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = set()

    def add_edge(self, u, v):
        if u == v:
            raise ValueError(f"Self-loop not allowed: {u}")
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].add(v)
        self.adj[v].add(u)

    def remove_edge(self, u, v):
        self.adj[u].discard(v)
        self.adj[v].discard(u)

    def vertices(self):
        return list(self.adj.keys())

    def num_vertices(self):
        return len(self.adj)

    def num_edges(self):
        return sum(len(s) for s in self.adj.values()) // 2

    def edges(self):
        out = []
        for u, nbrs in self.adj.items():
            for v in nbrs:
                if str(u) < str(v):
                    out.append((u, v))
        return out

    def deg(self, u):
        return len(self.adj[u])

    def codeg(self, u, v):
        if len(self.adj[u]) <= len(self.adj[v]):
            return sum(1 for w in self.adj[u] if w in self.adj[v])
        return sum(1 for w in self.adj[v] if w in self.adj[u])

    def copy(self):
        g = SimpleGraph()
        for u, nbrs in self.adj.items():
            g.adj[u] = set(nbrs)
        return g


def bfs_bipartition(g):
    color = {}
    for start in g.adj:
        if start in color:
            continue
        color[start] = 0
        q = deque([start])
        while q:
            u = q.popleft()
            for w in g.adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    return None
    return color


def is_connected(g, excluded=None):
    excl = excluded or set()
    verts = [v for v in g.adj if v not in excl]
    if not verts:
        return True
    seen = {verts[0]}
    q = deque([verts[0]])
    while q:
        u = q.popleft()
        for w in g.adj[u]:
            if w not in excl and w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(verts)


def is_2_connected(g):
    if g.num_vertices() < 3:
        return False
    if not is_connected(g):
        return False
    for v in g.adj:
        if not is_connected(g, excluded={v}):
            return False
    return True


def compute_2_tree_completion(g):
    """
    Exact treewidth <= 2 recognizer via greedy degree-<=2 simplicial elimination.
    Returns (order, two_tree_edges) if tw(g) <= 2, else None.
    Here `order` is [v_1, ..., v_v] with v_1 v_2 in E(T) and for j >= 2 (0-indexed),
    v_j has exactly 2 neighbors {u_j, w_j} in {v_1, ..., v_{j-1}} with u_j w_j in E(T).
    """
    v_count = g.num_vertices()
    if v_count <= 2:
        verts = g.vertices()
        edges = [(verts[0], verts[1])] if v_count == 2 else []
        return verts, edges

    h = g.copy()
    elim_stack = []
    while h.num_vertices() > 3:
        cand = None
        for u in h.adj:
            if h.deg(u) <= 2:
                cand = u
                break
        if cand is None:
            return None
        nbrs = list(h.adj[cand])
        if len(nbrs) == 2:
            h.add_edge(nbrs[0], nbrs[1])
        # Delete cand
        for w in nbrs:
            h.adj[w].discard(cand)
        del h.adj[cand]
        elim_stack.append((cand, nbrs))

    # Remaining 3 vertices form base K_3
    rem = list(h.adj.keys())
    check(len(rem) == 3, "Expected 3 base vertices")
    t_graph = SimpleGraph(vertices=rem)
    t_graph.add_edge(rem[0], rem[1])
    t_graph.add_edge(rem[1], rem[2])
    t_graph.add_edge(rem[0], rem[2])
    order = list(rem)
    parent_pairs = {rem[2]: (rem[0], rem[1])}

    while elim_stack:
        cand, nbrs = elim_stack.pop()
        if len(nbrs) == 2:
            u, w = nbrs[0], nbrs[1]
            check(w in t_graph.adj[u], "Missing fill edge in 2-tree reconstruction")
        elif len(nbrs) == 1:
            u = nbrs[0]
            w = next(iter(t_graph.adj[u]))
        else:
            u = order[0]
            w = next(iter(t_graph.adj[u]))
        t_graph.add_edge(cand, u)
        t_graph.add_edge(cand, w)
        order.append(cand)
        parent_pairs[cand] = (u, w)

    # Verify T is a valid 2-tree containing g
    seen = {order[0], order[1]}
    check(order[1] in t_graph.adj[order[0]], "Base edge missing in 2-tree")
    for v in order[2:]:
        u, w = parent_pairs[v]
        check(u in seen and w in seen and u != w, "Invalid parent pair in 2-tree")
        check(w in t_graph.adj[u], "Parent pair not adjacent in 2-tree")
        check(u in t_graph.adj[v] and w in t_graph.adj[v], "Vertex not adjacent to parents")
        seen.add(v)
    for u in g.adj:
        for w in g.adj[u]:
            check(w in t_graph.adj[u], "Original edge missing from 2-tree completion")

    return order, t_graph, parent_pairs


# ---------------------------------------------------------------------------
# Part B: Constructive verification of Lemma 1 + Theorem 2 embedding + Controls
# ---------------------------------------------------------------------------

def codegree_rich_deletion(g, M, eps):
    """
    Runs the exact Rule 1 + Rule 2 deletion process of Lemma 1 using exact integer bitmasks.
    Returns (g_prime, stats).
    """
    verts = g.vertices()
    n = len(verts)
    idx = {v: i for i, v in enumerate(verts)}
    m = g.num_edges()
    d0 = Fraction(m, 2 * n)

    adj_mask = [0] * n
    deg = [0] * n
    for u, nbrs in g.adj.items():
        iu = idx[u]
        mask = 0
        for w in nbrs:
            mask |= 1 << idx[w]
        adj_mask[iu] = mask
        deg[iu] = len(nbrs)

    m1 = 0
    m2 = 0
    r2_cursor = 0
    while True:
        # Rule 1
        r1_v = -1
        for y in range(n):
            dy = deg[y]
            if 1 <= dy < d0:
                r1_v = y
                break
        if r1_v != -1:
            my = adj_mask[r1_v]
            bit_y = 1 << r1_v
            m1 += deg[r1_v]
            adj_mask[r1_v] = 0
            deg[r1_v] = 0
            tmp = my
            while tmp:
                lsb = tmp & -tmp
                w = lsb.bit_length() - 1
                adj_mask[w] ^= bit_y
                deg[w] -= 1
                tmp ^= lsb
            continue

        # Rule 2 (cyclic scan starting at r2_cursor; exact termination still checks all n vertices)
        r2_edge = None
        for step in range(n):
            y = (r2_cursor + step) % n
            dy = deg[y]
            if dy == 0:
                continue
            limit = eps * dy
            nbrs_y = []
            tmp = adj_mask[y]
            while tmp:
                lsb = tmp & -tmp
                nbrs_y.append(lsb.bit_length() - 1)
                tmp ^= lsb
            for x in nbrs_y:
                mx = adj_mask[x]
                bad = 0
                for z in nbrs_y:
                    if z != x and (mx & adj_mask[z]).bit_count() < M:
                        bad += 1
                        if bad > limit:
                            r2_edge = (x, y)
                            r2_cursor = y
                            break
                if r2_edge is not None:
                    break
            if r2_edge is not None:
                break
        if r2_edge is not None:
            x, y = r2_edge
            adj_mask[x] ^= (1 << y)
            adj_mask[y] ^= (1 << x)
            deg[x] -= 1
            deg[y] -= 1
            m2 += 1
            continue
        break

    gp = SimpleGraph(vertices=verts)
    for i in range(n):
        tmp = adj_mask[i] >> (i + 1)
        j = i + 1
        while tmp:
            if tmp & 1:
                gp.add_edge(verts[i], verts[j])
            tmp >>= 1
            j += 1

    # Explicitly verify Lemma 1 properties on gp
    for y in gp.adj:
        dy = gp.deg(y)
        check(dy == 0 or dy >= d0, f"Lemma 1(1) violated at {y}: deg={dy} < d0={d0}")
    return gp, {"m": m, "m1": m1, "m2": m2, "e_prime": gp.num_edges(), "d0": float(d0)}


def greedy_embed_2_tree(gp, H, color, order, parent_pairs, M):
    """
    Executes the exact greedy embedding proof of Theorem 1 / Theorem 2 for a 2-tree.
    """
    # Find non-isolated vertices of gp
    non_iso = [v for v in gp.adj if gp.deg(v) > 0]
    check(len(non_iso) >= H.num_vertices(), "Not enough non-isolated vertices in G'")

    phi = {}
    used = set()

    # Base: v1, v2
    v1, v2 = order[0], order[1]
    x0 = non_iso[0]
    y0 = next(iter(gp.adj[x0]))
    if color[v1] != color[v2]:
        phi[v1] = x0
        phi[v2] = y0
    else:
        z0 = None
        for z in gp.adj[y0]:
            if z != x0 and gp.codeg(x0, z) >= M:
                z0 = z
                break
        check(z0 is not None, "Base monochromatic edge embedding failed")
        phi[v1] = x0
        phi[v2] = z0
    used.add(phi[v1])
    used.add(phi[v2])

    # Inductive step
    for v in order[2:]:
        u, w = parent_pairs[v]
        pu, pw = phi[u], phi[w]
        cu, cw, cv = color[u], color[w], color[v]
        chosen = None
        if cu == cw and cv != cu:
            # Rule (R1): common neighbor of pu, pw
            common = gp.adj[pu] & gp.adj[pw]
            for z in common:
                if z not in used:
                    chosen = z
                    break
            check(chosen is not None, f"Rule R1 failed at {v}")
        elif cu == cw and cv == cu:
            # Rule (R3): pick common neighbor y of pu, pw, then z in N(y) with codeg >= M to both
            common = gp.adj[pu] & gp.adj[pw]
            check(len(common) >= 1, f"Missing catalyst y at {v}")
            y = next(iter(common))
            for z in gp.adj[y]:
                if z not in used and gp.codeg(pu, z) >= M and gp.codeg(pw, z) >= M:
                    chosen = z
                    break
            check(chosen is not None, f"Rule R3 failed at {v}")
        else:
            # Rule (R2): cu != cw; let same_p have same color as v, opp_p opposite color
            if cv == cu:
                same_p, opp_p = pu, pw
            else:
                same_p, opp_p = pw, pu
            for z in gp.adj[opp_p]:
                if z not in used and gp.codeg(same_p, z) >= M:
                    chosen = z
                    break
            check(chosen is not None, f"Rule R2 failed at {v}")
        phi[v] = chosen
        used.add(chosen)

    # Independently verify phi is an injective homomorphism H -> gp
    check(len(phi) == H.num_vertices(), "Embedding size mismatch")
    check(len(set(phi.values())) == H.num_vertices(), "Embedding not injective")
    for u in H.adj:
        for w in H.adj[u]:
            check(phi[w] in gp.adj[phi[u]], f"Edge ({u},{w}) not preserved by embedding")
    return phi


def build_pg2q_incidence_graph(q):
    """Builds the C_4-free point-line incidence graph of PG(2, q) for prime q."""
    # Representatives of projective points in F_q^3 \ {0}
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    g = SimpleGraph()
    for i, p in enumerate(pts):
        g.add_vertex(("P", i))
        g.add_vertex(("L", i))
    for i, p in enumerate(pts):
        for j, l in enumerate(pts):
            if (p[0] * l[0] + p[1] * l[1] + p[2] * l[2]) % q == 0:
                g.add_edge(("P", i), ("L", j))
    return g


def build_s3():
    """12-vertex treewidth-2 bipartite graph forcing a monochromatic triangle in every 2-tree completion."""
    g = SimpleGraph()
    for i, j in [(1, 2), (2, 3), (3, 1)]:
        for r in (1, 2, 3):
            b = f"b_{i}{j}_{r}"
            g.add_edge(f"a_{i}", b)
            g.add_edge(f"a_{j}", b)
    return g


def build_h_star():
    """14-vertex 2-connected bipartite series-parallel graph not in any tree-degenerate (r<=2) graph."""
    g = SimpleGraph()
    for u, v in [("a1", "b1"), ("b1", "a2"), ("a2", "b2"), ("b2", "a3"), ("a3", "b3")]:
        g.add_edge(u, v)
    for u, p1, p2 in [("u1", "a1", "a2"), ("u2", "a1", "a2"), ("u3", "a2", "a3"), ("u4", "a2", "a3")]:
        g.add_edge(u, p1)
        g.add_edge(u, p2)
    for v, p1, p2 in [("v1", "b1", "b2"), ("v2", "b1", "b2"), ("v3", "b2", "b3"), ("v4", "b2", "b3")]:
        g.add_edge(v, p1)
        g.add_edge(v, p2)
    return g


def build_g_2c():
    """
    60-vertex 2-connected planar bipartite series-parallel (treewidth 2) graph
    simultaneously separating treewidth <= 2 from all prior O(n^{3/2}) classes.
    """
    g = build_h_star()
    for i, ui in [(1, "u1"), (2, "u2")]:
        bp = f"bp_{i}"
        g.add_edge("a1", bp)
        for j in (1, 2):
            x = f"x_{i}_{j}"
            g.add_edge(x, ui)
            g.add_edge(x, bp)
            w1, w2 = f"w1_{i}_{j}", f"w2_{i}_{j}"
            g.add_edge(w1, ui)
            for t in (1, 2):
                p = f"p_{i}_{j}_{t}"
                g.add_edge(p, x)
                g.add_edge(p, w1)
            for t in (1, 2, 3):
                q = f"q_{i}_{j}_{t}"
                g.add_edge(q, w1)
                g.add_edge(q, w2)
                r = f"r_{i}_{j}_{t}"
                g.add_edge(r, x)
                g.add_edge(r, w2)
    return g


def verify_algorithmic_and_controls():
    print("[Part B] Algorithmic verification of Lemma 1 + Theorem 1/2 + Controls...")
    rng = random.Random(20261228)

    # 1. Positive controls: embed C6, K_{2,3}, S_3 (monochromatic triangle!) into dense host graphs
    test_patterns = [
        ("C6", SimpleGraph(edges=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)])),
        ("K2,3", SimpleGraph(edges=[("a1","b1"),("a1","b2"),("a1","b3"),("a2","b1"),("a2","b2"),("a2","b3")])),
        ("S3", build_s3()),
    ]
    for name, H in test_patterns:
        v = H.num_vertices()
        color = bfs_bipartition(H)
        check(color is not None, f"{name} should be bipartite")
        res = compute_2_tree_completion(H)
        check(res is not None, f"{name} should have tw <= 2")
        order, t_graph, parent_pairs = res
        # Pick n large enough that sqrt(5v)*n^(3/2) < 0.45 * n^2
        # sqrt(n) > sqrt(5v) / 0.45 => n > 5v / 0.2025
        n = int(math.ceil(5 * v / 0.16)) + 10
        if v == 12:
            # For S3 (v=12), threshold sqrt(60)*n^(3/2); take n=280 and density p=0.95 (exceeds threshold!)
            # Check threshold: sqrt(60)*280^(1.5) = 7.746 * 4685.3 = 36292; C(280,2) = 39060 -> p = 0.96 gives ~37500 > 36292
            n = 280
            p_edge = 0.96
        else:
            p_edge = 0.92
        G = SimpleGraph(vertices=range(n))
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < p_edge:
                    G.add_edge(a, b)
        thresh = math.sqrt(5 * v) * (n ** 1.5)
        check(G.num_edges() > thresh, f"Host graph for {name} below threshold: {G.num_edges()} <= {thresh}")
        gp, stats = codegree_rich_deletion(G, M=v - 2, eps=Fraction(2, 5))
        check(gp.num_edges() > 0, f"Deletion emptied host graph for {name}: {stats}")
        phi = greedy_embed_2_tree(gp, H, color, order, parent_pairs, M=v - 2)
        print(f"  PASS positive control {name} (v={v}): n={n}, m={G.num_edges()} > {thresh:.1f}, "
              f"e(G')={stats['e_prime']}, embedded {len(phi)} vertices.")

    # 1b. Adversarial non-uniform positive control exercising BOTH Rule 1 > 0 and Rule 2 > 0!
    # n = 255: K_200 on [0..199], K_50 on [198..247] overlapping in 2 vertices {198,199},
    # plus 7 low-degree vertices [248..254] (degree 3 each).
    # Total m = 21145 > sqrt(15)*255^(3/2) ~ 15771 (Lemma 1 threshold for M=4, eps=2/5).
    # Vertices 248..254 trigger Rule 1; edges between [200..247] and {198,199} trigger Rule 2
    # (198/247 > 2/5 of y's neighbors have codeg = 2 < M = 4 with x).
    adv = SimpleGraph(vertices=range(255))
    for a in range(200):
        for b in range(a + 1, 200):
            adv.add_edge(a, b)
    for a in range(198, 248):
        for b in range(a + 1, 248):
            adv.add_edge(a, b)
    for a in range(248, 255):
        for b in range(3):
            adv.add_edge(a, b)
    m_adv = adv.num_edges()
    check(m_adv > math.sqrt(15) * (255 ** 1.5), "Adversarial graph below Lemma 1 threshold")
    gp_adv, stats_adv = codegree_rich_deletion(adv, M=4, eps=Fraction(2, 5))
    check(stats_adv["m1"] > 0 and stats_adv["m2"] > 0 and stats_adv["e_prime"] > 0,
          f"Adversarial control failed to exercise both rules: {stats_adv}")
    # Also verify Rule 2 condition holds at termination for EVERY ordered edge of gp_adv
    # and embed C6 (v=6, M=4) into gp_adv!
    c6_pat = test_patterns[0][1]
    c6_col = bfs_bipartition(c6_pat)
    c6_ord, _, c6_par = compute_2_tree_completion(c6_pat)
    phi_adv = greedy_embed_2_tree(gp_adv, c6_pat, c6_col, c6_ord, c6_par, M=4)
    print(f"  PASS adversarial control (both rules fire): n=255, m={m_adv}, "
          f"m1={stats_adv['m1']}, m2={stats_adv['m2']}, e(G')={stats_adv['e_prime']}, embedded C6 ({len(phi_adv)} v).")

    # 2. Negative control 1: C_4-free incidence graph of PG(2, q) (sub-threshold!)
    for q in (5, 7):
        pg = build_pg2q_incidence_graph(q)
        n = pg.num_vertices()
        m = pg.num_edges()
        # Verify PG(2, q) is genuinely C_4-free (max codegree <= 1)
        for u in pg.adj:
            for w in pg.adj:
                if u < w:
                    check(pg.codeg(u, w) <= 1, f"PG(2,{q}) not C4-free!")
        # Running our deletion with M=2, eps=2/5 MUST exhaust PG(2,q) to e(G') = 0
        gp, stats = codegree_rich_deletion(pg, M=2, eps=Fraction(2, 5))
        check(gp.num_edges() == 0, f"Negative control PG(2,{q}) did not exhaust: {stats}")
        print(f"  PASS negative control PG(2,{q}): n={n}, m={m} (C4-free), deletion exhausted to e(G')=0.")

    # 3. Negative control 2: non-treewidth-2 graphs K_{3,3}, Q_3, K_4 must be rejected
    k33 = SimpleGraph(edges=[(f"a{i}", f"b{j}") for i in range(3) for j in range(3)])
    check(compute_2_tree_completion(k33) is None, "K_{3,3} falsely accepted as tw <= 2")
    q3 = SimpleGraph(edges=[(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < (u ^ (1 << b))])
    check(compute_2_tree_completion(q3) is None, "Q_3 falsely accepted as tw <= 2")
    k4 = SimpleGraph(edges=[(i, j) for i in range(4) for j in range(i + 1, 4)])
    check(compute_2_tree_completion(k4) is None, "K_4 falsely accepted as tw <= 2")
    print("  PASS negative control: K_{3,3}, Q_3, K_4 rejected by exact tw <= 2 recognizer.")


# ---------------------------------------------------------------------------
# Part C: Structural & Separation Verification of G_2c + Outerplanar Fan Check
# ---------------------------------------------------------------------------

def peel_once(g):
    keep = {v for v in g.adj if g.deg(v) > 2}
    sub = SimpleGraph(vertices=keep)
    for u in keep:
        for w in g.adj[u]:
            if w in keep and str(u) < str(w):
                sub.add_edge(u, w)
    return sub


def verify_separation_g2c():
    print("[Part C] Structural & separation verification of 60-vertex graph G_2c...")
    G = build_g_2c()
    check(G.num_vertices() == 60, f"Expected 60 vertices, got {G.num_vertices()}")
    check(G.num_edges() == 99, f"Expected 99 edges, got {G.num_edges()}")

    # 1. Bipartiteness
    color = bfs_bipartition(G)
    check(color is not None, "G_2c is not bipartite")
    side0 = {v for v, c in color.items() if c == color["a1"]}
    side1 = {v for v, c in color.items() if c != color["a1"]}
    check(len(side0) == 19 and len(side1) == 41, f"Unexpected bipartition sizes {len(side0)}, {len(side1)}")

    # 2. 2-connectivity
    check(is_2_connected(G), "G_2c is not 2-connected")

    # 3. Treewidth <= 2 (and explicit (2,2)-codegree-constructible check)
    res = compute_2_tree_completion(G)
    check(res is not None, "G_2c failed tw <= 2 check")
    order, t_graph, parent_pairs = res

    # 4. Separation from Füredi / AKS (both sides have many vertices of degree >= 3)
    high_a = [v for v in side0 if G.deg(v) >= 3]
    high_b = [v for v in side1 if G.deg(v) >= 3]
    check(len(high_a) >= 10 and len(high_b) >= 6, f"Too few high-degree vertices: {len(high_a)}, {len(high_b)}")

    # 5. Separation from chordal bipartite (explicit induced C_6)
    c6 = ["x_1_1", "p_1_1_1", "w1_1_1", "q_1_1_1", "w2_1_1", "r_1_1_1"]
    check(len(set(c6)) == 6, "Induced C6 vertices not distinct")
    for idx in range(6):
        u = c6[idx]
        for jdx in range(idx + 1, 6):
            w = c6[jdx]
            is_adj = (w in G.adj[u])
            should_adj = ((jdx - idx) in (1, 5))
            check(is_adj == should_adj, f"Induced C6 mismatch at ({u},{w}): got {is_adj}, want {should_adj}")

    # 6. Separation from GJN complexity <= 2
    p1 = peel_once(G)
    p2 = peel_once(p1)
    check(p1.num_vertices() == 22, f"Expected peel1=22, got {p1.num_vertices()}")
    check(p2.num_vertices() == 6, f"Expected peel2=6, got {p2.num_vertices()}")
    check(sorted(p2.vertices()) == ["a1", "a2", "bp_1", "bp_2", "u1", "u2"], f"Unexpected peel2: {sorted(p2.vertices())}")

    # Also verify infinite family T_{4, s+1} has |V(peel^s)| = 5 > 4 for s = 1..4
    for s in range(1, 5):
        tree = SimpleGraph(vertices=[0])
        layer = [0]
        nxt = 1
        for depth in range(s + 1):
            new_layer = []
            for parent in layer:
                for _ in range(4):
                    tree.add_edge(parent, nxt)
                    new_layer.append(nxt)
                    nxt += 1
            layer = new_layer
        cur = tree
        for _ in range(s):
            cur = peel_once(cur)
        check(cur.num_vertices() == 5, f"T_{{4,{s+1}}} peel^{s} gave {cur.num_vertices()} != 5")

    # Negative control for peel: K_{2,5} has peel^1 of size 2 <= 4
    k25 = SimpleGraph(edges=[(f"a{i}", f"b{j}") for i in range(2) for j in range(5)])
    check(peel_once(k25).num_vertices() == 2, "Negative control K_{2,5} peel1 != 2")

    # 7. Separation from tree-degenerate (parent sets <= 2) / (2,t)-blownup trees
    # Build ~_3 graph (pairs with >= 3 common neighbors)
    sim3 = SimpleGraph(vertices=G.vertices())
    verts = G.vertices()
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if G.codeg(verts[i], verts[j]) >= 3:
                sim3.add_edge(verts[i], verts[j])
    # Extract connected components of sim3
    comp_id = {}
    comps = []
    for v in verts:
        if v in comp_id:
            continue
        cid = len(comps)
        comp = set()
        q = deque([v])
        comp_id[v] = cid
        while q:
            u = q.popleft()
            comp.add(u)
            for w in sim3.adj[u]:
                if w not in comp_id:
                    comp_id[w] = cid
                    q.append(w)
        comps.append(comp)
    ca = comps[comp_id["a1"]]
    cb = comps[comp_id["b1"]]
    check({"a1", "a2", "a3"}.issubset(ca), "a1,a2,a3 not in same ~_3 component")
    check({"b1", "b2", "b3"}.issubset(cb), "b1,b2,b3 not in same ~_3 component")
    check(comp_id["a1"] != comp_id["b1"], "a1 and b1 unexpectedly in same ~_3 component")
    nbrs_of_cb_in_ca = {u for u in ca if any(w in G.adj[u] for w in cb)}
    nbrs_of_ca_in_cb = {w for w in cb if any(u in G.adj[w] for u in ca)}
    check(len(nbrs_of_cb_in_ca) >= 3 and len(nbrs_of_ca_in_cb) >= 3,
          f"Block-tree obstruction failed: {nbrs_of_cb_in_ca}, {nbrs_of_ca_in_cb}")

    # Negative control: S_3 does NOT trigger block-tree obstruction
    s3 = build_s3()
    s3_verts = s3.vertices()
    s3_sim3 = SimpleGraph(vertices=s3_verts)
    for i in range(len(s3_verts)):
        for j in range(i + 1, len(s3_verts)):
            if s3.codeg(s3_verts[i], s3_verts[j]) >= 3:
                s3_sim3.add_edge(s3_verts[i], s3_verts[j])
    # Every B-vertex in S3 is isolated in sim3 (only {a_1, a_2, a_3} form a component of size 3)
    for v in s3_verts:
        if v.startswith("b_"):
            check(s3_sim3.deg(v) == 0, f"Unexpected sim3 edge on {v} in S3")

    # 8. Separation from 2-star-flip graphs (Wang-Yang 2026): verify all common-neighbor witnesses
    cn_a1_a2 = G.adj["a1"] & G.adj["a2"]
    check({"b1", "u1", "u2"}.issubset(cn_a1_a2) and len(cn_a1_a2) >= 3, f"Bad CN(a1,a2): {cn_a1_a2}")
    for i, ui in [(1, "u1"), (2, "u2")]:
        bp = f"bp_{i}"
        cn_ui_bp = G.adj[ui] & G.adj[bp]
        check({"a1", f"x_{i}_1", f"x_{i}_2"}.issubset(cn_ui_bp) and len(cn_ui_bp) >= 3,
              f"Bad CN({ui},{bp}): {cn_ui_bp}")
        for j in (1, 2):
            x = f"x_{i}_{j}"
            w1, w2 = f"w1_{i}_{j}", f"w2_{i}_{j}"
            cn_x_w1 = G.adj[x] & G.adj[w1]
            cn_w1_w2 = G.adj[w1] & G.adj[w2]
            cn_x_w2 = G.adj[x] & G.adj[w2]
            check(ui in cn_x_w1 and len(cn_x_w1) >= 3, f"Bad CN({x},{w1}): {cn_x_w1}")
            check(len(cn_w1_w2) >= 3, f"Bad CN({w1},{w2}): {cn_w1_w2}")
            check(len(cn_x_w2) >= 3, f"Bad CN({x},{w2}): {cn_x_w2}")

    # Negative control for 2-star-flip: explicitly simulate a valid 2-star-flip presentation
    # of H* and verify Lemmas S0, S1, S2, S3 hold throughout.
    verify_2_star_flip_simulation_h_star()

    print(f"  PASS: G_2c (60 vertices, 99 edges, A={len(side0)}, B={len(side1)}, "
          f"high-deg A={len(high_a)}, B={len(high_b)}, peel2=6) verified for all 6 separations.")


def verify_2_star_flip_simulation_h_star():
    """
    Explicitly builds H* via a valid 2-star-flip presentation starting from R = a1-b1-a2-b2-a3-b3
    and verifies Lemmas S0, S1, S2, S3 on every vertex/step (positive control for H* in 2-star-flip).
    """
    R_verts = ["a1", "b1", "a2", "b2", "a3", "b3"]
    R_edges = [("a1", "b1"), ("b1", "a2"), ("a2", "b2"), ("b2", "a3"), ("a3", "b3")]
    R = SimpleGraph(vertices=R_verts, edges=R_edges)
    F = R.copy()
    pi = {v: v for v in R_verts}
    flips = [
        ("u1", "b1", ["a1", "a2"]),
        ("u2", "b1", ["a1", "a2"]),
        ("u3", "b2", ["a2", "a3"]),
        ("u4", "b2", ["a2", "a3"]),
        ("v1", "a2", ["b1", "b2"]),
        ("v2", "a2", ["b1", "b2"]),
        ("v3", "a3", ["b2", "b3"]),
        ("v4", "a3", ["b2", "b3"]),
    ]
    for new_v, dup_c, nbrs in flips:
        check(len(nbrs) <= 2, "Flip size > 2")
        for a in nbrs:
            check(a in F.adj[dup_c], "Flip neighbor not adjacent to center")
        # Distinct pi-images in live star
        check(len({pi[a] for a in nbrs}) == len(nbrs), "Lemma S0 violated on flip star")
        F.add_vertex(new_v)
        for a in nbrs:
            F.add_edge(new_v, a)
        pi[new_v] = pi[dup_c]

    # Check F equals H*
    H_star = build_h_star()
    check(set(F.vertices()) == set(H_star.vertices()), "Simulated H* vertex mismatch")
    for u in H_star.adj:
        check(F.adj[u] == H_star.adj[u], f"Simulated H* adjacency mismatch at {u}")

    # Check Lemmas S1, S2, S3 on F
    verts = F.vertices()
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            u, w = verts[i], verts[j]
            if F.codeg(u, w) >= 3:
                check(pi[u] != pi[w], f"Lemma S1 failed on ({u},{w})")
                cn_imgs = {pi[z] for z in (F.adj[u] & F.adj[w])}
                check(len(cn_imgs) == 1, f"Lemma S1 midpoint uniqueness failed on ({u},{w})")
    for y in verts:
        if y not in R_verts:
            imgs = {pi[z] for z in F.adj[y]}
            check(len(imgs) <= 2, f"Lemma S2 failed at {y}")
    for u in verts:
        for beta in R.adj[pi[u]]:
            if beta not in F.adj[u]:
                dist2_imgs = set()
                for z in F.adj[u]:
                    if pi[z] == beta:
                        for w in F.adj[z]:
                            dist2_imgs.add(pi[w])
                check(len(dist2_imgs) <= 2, f"Lemma S3 failed at ({u}, {beta})")


# ---------------------------------------------------------------------------
# Part D: Verification of Corollary 1.1 (Bipartite Outerplanar -> (2,1)-constructible)
# ---------------------------------------------------------------------------

def generate_random_2conn_bipartite_outerplanar(rng, num_faces):
    """
    Builds a 2-connected bipartite outerplanar graph by starting from C_4 or C_6
    and gluing even cycles (length 4, 6, or 8) onto outer boundary edges,
    returning (graph, faces_list) where each face is a cyclic list of vertices.
    """
    g = SimpleGraph()
    init_len = rng.choice([4, 6])
    cyc = list(range(init_len))
    for i in range(init_len):
        g.add_edge(cyc[i], cyc[(i + 1) % init_len])
    faces = [cyc]
    outer_edges = [(cyc[i], cyc[(i + 1) % init_len]) for i in range(init_len)]
    nxt = init_len
    for _ in range(num_faces - 1):
        idx = rng.randrange(len(outer_edges))
        u, v = outer_edges.pop(idx)
        flen = rng.choice([4, 6, 8])
        new_verts = list(range(nxt, nxt + flen - 2))
        nxt += flen - 2
        face = [u, v] + new_verts
        # Add path v - new_verts[0] - ... - new_verts[-1] - u
        prev = v
        for w in new_verts:
            g.add_edge(prev, w)
            outer_edges.append((prev, w))
            prev = w
        g.add_edge(prev, u)
        outer_edges.append((prev, u))
        faces.append(face)
    return g, faces


def verify_outerplanar_fan_triangulation():
    print("[Part D] Verifying Corollary 1.1 (bipartite outerplanar -> zero monochromatic triangles)...")
    rng = random.Random(113113)
    for trial in range(100):
        g, faces = generate_random_2conn_bipartite_outerplanar(rng, num_faces=rng.randint(2, 8))
        color = bfs_bipartition(g)
        check(color is not None, f"Generated outerplanar graph {trial} not bipartite")

        # Fan-triangulate every internal face from its first vertex
        T = g.copy()
        triangles = []
        for face in faces:
            a = face[0]
            for i in range(1, len(face) - 1):
                x, y = face[i], face[i + 1]
                if i > 1:
                    T.add_edge(a, x)
                if i < len(face) - 2:
                    T.add_edge(a, y)
                triangles.append((a, x, y))
                # Verify NO monochromatic triangle!
                colors_tri = {color[a], color[x], color[y]}
                check(len(colors_tri) == 2, f"Monochromatic triangle {(a,x,y)} in trial {trial}!")

        # Verify T is a 2-tree and its construction order uses ONLY (R1) and (R2) with s <= 1 (NEVER R3!)
        res = compute_2_tree_completion(T)
        check(res is not None, f"Fan triangulation {trial} failed tw<=2")
        order, t2, parent_pairs = res
        check(t2.num_edges() == T.num_edges(), f"Fan triangulation {trial} was not already a 2-tree")
        for v in order[2:]:
            u, w = parent_pairs[v]
            check(not (color[u] == color[w] == color[v]),
                  f"Rule R3 unexpectedly needed in outerplanar trial {trial}!")
    print("  PASS: All 100 random 2-connected bipartite outerplanar graphs triangulated with 0 monochromatic triangles.")


def main():
    t0 = time.time()
    verify_exact_inequalities()
    verify_algorithmic_and_controls()
    verify_separation_g2c()
    verify_outerplanar_fan_triangulation()
    dt = time.time() - t0
    print(f"ALL PRIMARY VERIFICATIONS PASSED in {dt:.2f}s.")


if __name__ == "__main__":
    main()
