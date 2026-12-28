#!/usr/bin/env python3
"""
Second, independently implemented verifier for Erdős Problem #113 partial results.
Uses NetworkX and NumPy adjacency-matrix squaring (A^2) when available, with an
equivalent zero-dependency pure-Python 3 stdlib fallback so `sh run_all.sh` runs
in any fresh Python 3 environment. Explicitly checks tree-decomposition axioms
directly, verifies Theorem 2 (k = 3) on Füredi's universal graph U^+(4, 2, 1),
and runs both positive and negative controls (without relying on `assert`).
"""

import math
import random
import sys
import time
from collections import deque

try:
    import networkx as nx
    import numpy as np
    HAS_NX_NP = True
except ImportError:
    HAS_NX_NP = False


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"INDEPENDENT CHECK FAILED: {msg}")


# ---------------------------------------------------------------------------
# 1. Explicit raw edge list of the 60-vertex graph G_2c (independent of builder code)
# ---------------------------------------------------------------------------

def raw_g2c_edges():
    """Returns the explicit 99-edge list of G_2c by enumerating its named blocks."""
    edges = [
        # Core H* (14 vertices, 21 edges)
        ("a1", "b1"), ("b1", "a2"), ("a2", "b2"), ("b2", "a3"), ("a3", "b3"),
        ("u1", "a1"), ("u1", "a2"), ("u2", "a1"), ("u2", "a2"),
        ("u3", "a2"), ("u3", "a3"), ("u4", "a2"), ("u4", "a3"),
        ("v1", "b1"), ("v1", "b2"), ("v2", "b1"), ("v2", "b2"),
        ("v3", "b2"), ("v3", "b3"), ("v4", "b2"), ("v4", "b3"),
        # K_{2,3} attachments on (a1, u1) and (a1, u2) (6 new vertices, 10 new edges)
        ("a1", "bp1"), ("x11", "u1"), ("x11", "bp1"), ("x12", "u1"), ("x12", "bp1"),
        ("a1", "bp2"), ("x21", "u2"), ("x21", "bp2"), ("x22", "u2"), ("x22", "bp2"),
    ]
    for tag, x, u in [("11", "x11", "u1"), ("12", "x12", "u1"),
                      ("21", "x21", "u2"), ("22", "x22", "u2")]:
        w1, w2 = f"w1_{tag}", f"w2_{tag}"
        edges.append((w1, u))
        for k in (1, 2):
            p = f"p_{tag}_{k}"
            edges.append((p, x))
            edges.append((p, w1))
        for k in (1, 2, 3):
            q = f"q_{tag}_{k}"
            edges.append((q, w1))
            edges.append((q, w2))
            r = f"r_{tag}_{k}"
            edges.append((r, x))
            edges.append((r, w2))
    return edges


# --- Minimal stdlib graph helpers (used when networkx/numpy are absent) ---
def adj_from_edges(edges):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    return adj


def stdlib_is_connected(adj, subset=None):
    nodes = set(adj.keys()) if subset is None else set(subset)
    if not nodes:
        return True
    start = next(iter(nodes))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w in nodes and w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(nodes)


def stdlib_is_tree(adj):
    n = len(adj)
    m = sum(len(v) for v in adj.values()) // 2
    return n >= 1 and m == n - 1 and stdlib_is_connected(adj)


def stdlib_bipartite_sets(adj):
    color = {}
    for s in adj:
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    return None
    a = {v for v, c in color.items() if c == 0}
    b = {v for v, c in color.items() if c == 1}
    return a, b


def stdlib_is_biconnected(adj):
    nodes = list(adj.keys())
    if len(nodes) < 3 or not stdlib_is_connected(adj):
        return False
    all_v = set(nodes)
    for rem in nodes:
        if not stdlib_is_connected(adj, all_v - {rem}):
            return False
    return True


def build_explicit_width2_tree_decomposition_g2c_raw():
    tree_edges = []
    bags = {}

    def add_bag(name, verts, parent=None):
        bags[name] = frozenset(verts)
        if parent is not None:
            tree_edges.append((name, parent))

    add_bag("T1", ["a1", "b1", "a2"])
    add_bag("T2", ["b1", "a2", "b2"], "T1")
    add_bag("T3", ["a2", "b2", "a3"], "T2")
    add_bag("T4", ["b2", "a3", "b3"], "T3")
    add_bag("B_u1", ["a1", "a2", "u1"], "T1")
    add_bag("B_u2", ["a1", "a2", "u2"], "T1")
    add_bag("B_u3", ["a2", "a3", "u3"], "T3")
    add_bag("B_u4", ["a2", "a3", "u4"], "T3")
    add_bag("B_v1", ["b1", "b2", "v1"], "T2")
    add_bag("B_v2", ["b1", "b2", "v2"], "T2")
    add_bag("B_v3", ["b2", "b3", "v3"], "T4")
    add_bag("B_v4", ["b2", "b3", "v4"], "T4")

    for i, ui, par in [(1, "u1", "B_u1"), (2, "u2", "B_u2")]:
        bp = f"bp{i}"
        add_bag(f"B_bp{i}", ["a1", ui, bp], par)
        for j in (1, 2):
            tag = f"{i}{j}"
            x = f"x{tag}"
            w1, w2 = f"w1_{tag}", f"w2_{tag}"
            add_bag(f"B_x{tag}", [ui, bp, x], f"B_bp{i}")
            add_bag(f"B_w1_{tag}", [x, ui, w1], f"B_x{tag}")
            add_bag(f"B_w2_{tag}", [x, w1, w2], f"B_w1_{tag}")
            for k in (1, 2):
                add_bag(f"B_p_{tag}_{k}", [x, w1, f"p_{tag}_{k}"], f"B_w1_{tag}")
            for k in (1, 2, 3):
                add_bag(f"B_q_{tag}_{k}", [w1, w2, f"q_{tag}_{k}"], f"B_w2_{tag}")
                add_bag(f"B_r_{tag}_{k}", [x, w2, f"r_{tag}_{k}"], f"B_w2_{tag}")
    return tree_edges, bags


def check_tree_decomposition_axioms_stdlib(adj, tree_edges, bags):
    t_adj = adj_from_edges(tree_edges)
    require(stdlib_is_tree(t_adj), "Decomposition index graph is not a tree")
    require(set(t_adj.keys()) == set(bags.keys()), "Bag keys mismatch tree nodes")
    max_bag = max(len(b) for b in bags.values())
    require(max_bag <= 3, f"Treewidth > 2: max bag size {max_bag}")
    covered_v = set().union(*bags.values())
    require(covered_v == set(adj.keys()), "Not all vertices covered by bags")
    for u, nbs in adj.items():
        for v in nbs:
            if u < v:
                require(any((u in b and v in b) for b in bags.values()),
                        f"Edge ({u},{v}) not contained in any bag")
    for v in adj:
        t_nodes = [t for t, b in bags.items() if v in b]
        require(len(t_nodes) >= 1 and stdlib_is_connected(t_adj, t_nodes),
                f"Running intersection violated at vertex {v}")


def verify_g2c_independently():
    backend = "NetworkX + NumPy A^2" if HAS_NX_NP else "pure-Python stdlib matrix/BFS"
    print(f"[Indep 1] Verifying 60-vertex G_2c via {backend} + explicit tree decomposition...")
    edges = raw_g2c_edges()
    adj = adj_from_edges(edges)
    nodes = sorted(adj.keys())
    idx = {v: i for i, v in enumerate(nodes)}
    n_v = len(nodes)
    n_e = sum(len(s) for s in adj.values()) // 2
    require(n_v == 60, f"Nodes={n_v} != 60")
    require(n_e == 99, f"Edges={n_e} != 99")

    parts = stdlib_bipartite_sets(adj)
    require(parts is not None, "G_2c not bipartite")
    part_a, part_b = parts
    if "a1" not in part_a:
        part_a, part_b = part_b, part_a
    require(len(part_a) == 19 and len(part_b) == 41, f"Parts={len(part_a)},{len(part_b)}")
    require(stdlib_is_biconnected(adj), "G_2c not biconnected")

    tree_edges, bags = build_explicit_width2_tree_decomposition_g2c_raw()
    check_tree_decomposition_axioms_stdlib(adj, tree_edges, bags)
    require(n_e > n_v - 1, "G_2c is a forest (so tw would be 1, not 2)")

    if HAS_NX_NP:
        G = nx.Graph()
        G.add_edges_from(edges)
        is_planar, _ = nx.check_planarity(G)
        require(is_planar, "G_2c not planar")
        tw_ub, _ = nx.algorithms.approximation.treewidth_min_degree(G)
        require(tw_ub == 2, f"NetworkX treewidth_min_degree gave {tw_ub} != 2")
        A = nx.to_numpy_array(G, nodelist=nodes, dtype=np.int64)
        A2 = A @ A
        np.fill_diagonal(A2, 0)
        codeg = lambda u, w: int(A2[idx[u], idx[w]])
    else:
        # Pure-Python adjacency-matrix squaring A^2 (independent of bitmasks)
        A_mat = [[1 if nodes[j] in adj[nodes[i]] else 0 for j in range(n_v)] for i in range(n_v)]
        A2_mat = [[0] * n_v for _ in range(n_v)]
        for i in range(n_v):
            for k in range(n_v):
                if A_mat[i][k]:
                    row_k = A_mat[k]
                    row_i2 = A2_mat[i]
                    for j in range(n_v):
                        row_i2[j] += row_k[j]
            A2_mat[i][i] = 0
        codeg = lambda u, w: A2_mat[idx[u]][idx[w]]

    # Verify ~_3 components (pairs with codeg >= 3)
    sim3 = {v: set() for v in nodes}
    for i in range(n_v):
        for j in range(i + 1, n_v):
            if codeg(nodes[i], nodes[j]) >= 3:
                sim3[nodes[i]].add(nodes[j])
                sim3[nodes[j]].add(nodes[i])

    def comp_of(start):
        seen = {start}
        q = deque([start])
        while q:
            u = q.popleft()
            for w in sim3[u]:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
        return seen

    comp_a = comp_of("a1")
    comp_b = comp_of("b1")
    require({"a1", "a2", "a3"}.issubset(comp_a), "a1,a2,a3 not in same ~_3 component")
    require({"b1", "b2", "b3"}.issubset(comp_b), "b1,b2,b3 not in same ~_3 component")
    cross_a = {u for u in comp_a if any(v in adj[u] for v in comp_b)}
    cross_b = {v for v in comp_b if any(u in adj[v] for u in comp_a)}
    require(len(cross_a) >= 3 and len(cross_b) >= 3, "Tree-degenerate separation failed")

    # Verify all 2-star-flip witness codegrees from A^2
    require(codeg("a1", "a2") == 3, "codeg(a1,a2) != 3")
    for tag, ui, bp in [("1", "u1", "bp1"), ("2", "u2", "bp2")]:
        require(codeg(ui, bp) == 3, f"codeg({ui},{bp}) != 3")
        for j in ("1", "2"):
            x = f"x{tag}{j}"
            w1, w2 = f"w1_{tag}{j}", f"w2_{tag}{j}"
            require(codeg(x, w1) == 3, f"codeg({x},{w1}) != 3")
            require(codeg(w1, w2) == 3, f"codeg({w1},{w2}) != 3")
            require(codeg(x, w2) == 3, f"codeg({x},{w2}) != 3")
            require(x in adj[ui] and w1 in adj[ui], f"{ui} not common neighbor of {x},{w1}")

    # Verify induced C_6
    c6_nodes = ["x11", "p_11_1", "w1_11", "q_11_1", "w2_11", "r_11_1"]
    c6_set = set(c6_nodes)
    c6_degs = [len(adj[v] & c6_set) for v in c6_nodes]
    require(all(d == 2 for d in c6_degs) and stdlib_is_connected(adj, c6_set), "Not an induced C6")

    # Verify peel^2
    p1 = {v for v in nodes if len(adj[v]) > 2}
    p2 = {v for v in p1 if len(adj[v] & p1) > 2}
    require(len(p1) == 22 and len(p2) == 6, f"Peel sizes mismatch: {len(p1)}, {len(p2)}")

    # Negative control: K_{3,3} cannot have a width-2 elimination (min degree is 3!)
    k33_edges = [(f"l{i}", f"r{j}") for i in range(3) for j in range(3)]
    k33_adj = adj_from_edges(k33_edges)
    require(min(len(s) for s in k33_adj.values()) == 3, "Negative control K_{3,3} min degree != 3")
    if HAS_NX_NP:
        tw_k33, _ = nx.algorithms.approximation.treewidth_min_degree(nx.complete_bipartite_graph(3, 3))
        require(tw_k33 == 3, f"Negative control K_{{3,3}} gave tw={tw_k33} != 3")

    print(f"  PASS: G_2c independently verified ({len(bags)} bags, max bag=3, biconnected, A^2 & peel2 match).")


# ---------------------------------------------------------------------------
# 2. Matrix-based independent verification of Lemma 1 + Theorem 2 (k = 3, U^+(4,2,1))
# ---------------------------------------------------------------------------

def matrix_codegree_deletion_np(A_init, M, eps):
    A = A_init.copy().astype(np.int64)
    n = A.shape[0]
    m = int(A.sum()) // 2
    d0 = m / (2.0 * n)
    m1 = 0
    m2 = 0
    p_num, q_den = eps
    while True:
        degs = A.sum(axis=1)
        low = np.where((degs >= 1) & (degs < d0))[0]
        if len(low) > 0:
            y = int(low[0])
            m1 += int(degs[y])
            A[y, :] = 0
            A[:, y] = 0
            continue
        A2 = A @ A
        np.fill_diagonal(A2, 0)
        bad_mask = (A2 < M).astype(np.int64)
        np.fill_diagonal(bad_mask, 0)
        bad_counts = bad_mask @ A
        viol = (A == 1) & (bad_counts * q_den > p_num * degs[np.newaxis, :])
        xs, ys = np.where(viol)
        if len(xs) > 0:
            x, y = int(xs[0]), int(ys[0])
            A[x, y] = 0
            A[y, x] = 0
            m2 += 1
            continue
        break
    return A, {"m": m, "m1": m1, "m2": m2, "e_prime": int(A.sum()) // 2}


def matrix_codegree_deletion_stdlib(n, adj_sets, M, eps):
    adj = [set(s) for s in adj_sets]
    m = sum(len(s) for s in adj) // 2
    d0 = m / (2.0 * n)
    m1 = 0
    m2 = 0
    p_num, q_den = eps
    # Maintain codegree table dynamically on edge deletions (independent of bitmasks!)
    codeg = [[0] * n for _ in range(n)]
    for y in range(n):
        ny = list(adj[y])
        for a_i in range(len(ny)):
            u = ny[a_i]
            row_u = codeg[u]
            for b_i in range(a_i + 1, len(ny)):
                w = ny[b_i]
                row_u[w] += 1
                codeg[w][u] += 1

    def remove_edge(u, v):
        adj[u].remove(v)
        adj[v].remove(u)
        # u is no longer a common neighbor of v and w in adj[u]
        for w in adj[u]:
            codeg[v][w] -= 1
            codeg[w][v] -= 1
        # v is no longer a common neighbor of u and w in adj[v]
        for w in adj[v]:
            codeg[u][w] -= 1
            codeg[w][u] -= 1

    while True:
        fired = False
        for y in range(n):
            dy = len(adj[y])
            if 1 <= dy < d0:
                m1 += dy
                for u in list(adj[y]):
                    remove_edge(y, u)
                fired = True
                break
        if fired:
            continue
        for x in range(n):
            if not adj[x]:
                continue
            cx = codeg[x]
            for y in sorted(adj[x]):
                dy = len(adj[y])
                bad = 0
                for z in adj[y]:
                    if z != x and cx[z] < M:
                        bad += 1
                if bad * q_den > p_num * dy:
                    remove_edge(x, y)
                    m2 += 1
                    fired = True
                    break
            if fired:
                break
        if not fired:
            break
    return adj, codeg, {"m": m, "m1": m1, "m2": m2, "e_prime": sum(len(s) for s in adj) // 2}


def verify_theorem2_u_plus_4_2_1():
    backend = "NumPy A^2" if HAS_NX_NP else "dynamic codegree-table stdlib"
    print(f"[Indep 2] Testing Theorem 2 (k = 3) on U^+(4, 2, 1) via {backend} deletion...")
    u_edges = []
    for i in range(4):
        u_edges.append(("y", f"x{i}"))
    for i in range(4):
        for j in range(i + 1, 4):
            u_edges.append((f"z{i}{j}", f"x{i}"))
            u_edges.append((f"z{i}{j}", f"x{j}"))
    u_adj = adj_from_edges(u_edges)
    v = len(u_adj)
    require(v == 11, f"U^+(4,2,1) nodes={v} != 11")
    require(stdlib_bipartite_sets(u_adj) is not None, "U^+(4,2,1) not bipartite")

    n = 350
    M = v - 2  # = 9
    thresh = math.sqrt(7 * v) * (n ** 1.5)

    if HAS_NX_NP:
        rng = np.random.default_rng(1132026)
        upper = (rng.random((n, n)) < 0.97).astype(np.int64)
        upper = np.triu(upper, 1)
        A = upper + upper.T
        m = int(A.sum()) // 2
        require(m > thresh, f"Host m={m} <= thresh={thresh}")
        Ap, stats = matrix_codegree_deletion_np(A, M=M, eps=(2, 7))
        require(stats["e_prime"] > 0, f"Deletion emptied host for U^+(4,2,1): {stats}")
        A2 = Ap @ Ap
        np.fill_diagonal(A2, 0)
        degs = Ap.sum(axis=1)
        y_img = int(np.where(degs > 0)[0][0])
        ny = list(np.where(Ap[y_img] == 1)[0])
        has_edge_orig = lambda a, b: A[a, b] == 1
        get_codeg = lambda a, b: int(A2[a, b])
        common_nbs = lambda a, b: [int(z) for z in np.where((Ap[a] == 1) & (Ap[b] == 1))[0]]
    else:
        rng = random.Random(1132026)
        adj_init = [set() for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.97:
                    adj_init[i].add(j)
                    adj_init[j].add(i)
        m = sum(len(s) for s in adj_init) // 2
        require(m > thresh, f"Host m={m} <= thresh={thresh}")
        adj_p, codeg_p, stats = matrix_codegree_deletion_stdlib(n, adj_init, M=M, eps=(2, 7))
        require(stats["e_prime"] > 0, f"Deletion emptied host for U^+(4,2,1): {stats}")
        y_img = next(i for i in range(n) if adj_p[i])
        ny = sorted(adj_p[y_img])
        has_edge_orig = lambda a, b: b in adj_init[a]
        get_codeg = lambda a, b: codeg_p[a][b]
        common_nbs = lambda a, b: sorted(adj_p[a] & adj_p[b])

    xs = []
    for _ in range(4):
        cand = next((int(z) for z in ny if int(z) not in xs and all(get_codeg(u, int(z)) >= M for u in xs)), None)
        require(cand is not None, "Failed Rule R2 (k=3) embedding for x_i")
        xs.append(cand)
    used = {y_img} | set(xs)
    phi = {"y": y_img}
    for i in range(4):
        phi[f"x{i}"] = xs[i]
    for i in range(4):
        for j in range(i + 1, 4):
            cand = next((z for z in common_nbs(xs[i], xs[j]) if z not in used), None)
            require(cand is not None, f"Failed Rule R1 embedding for z{i}{j}")
            phi[f"z{i}{j}"] = cand
            used.add(cand)

    require(len(phi) == 11 and len(set(phi.values())) == 11, "Embedding not injective")
    for u, w in u_edges:
        require(has_edge_orig(phi[u], phi[w]), f"Edge ({u},{w}) missing in host")

    # Negative control 1 & adversarial 2-rule control
    if HAS_NX_NP:
        u_sp = np.triu((rng.random((100, 100)) < 0.1).astype(np.int64), 1)
        A_sp = u_sp + u_sp.T
        _, stats_sp = matrix_codegree_deletion_np(A_sp, M=9, eps=(2, 7))
        require(stats_sp["e_prime"] == 0, f"Negative control G(100,0.1) did not exhaust: {stats_sp}")
        A_adv = np.zeros((255, 255), dtype=np.int64)
        A_adv[:200, :200] = 1
        A_adv[198:248, 198:248] = 1
        A_adv[248:255, :3] = 1
        A_adv[:3, 248:255] = 1
        np.fill_diagonal(A_adv, 0)
        _, stats_adv = matrix_codegree_deletion_np(A_adv, M=4, eps=(2, 5))
    else:
        adj_sp = [set() for _ in range(100)]
        for i in range(100):
            for j in range(i + 1, 100):
                if rng.random() < 0.1:
                    adj_sp[i].add(j); adj_sp[j].add(i)
        _, _, stats_sp = matrix_codegree_deletion_stdlib(100, adj_sp, M=9, eps=(2, 7))
        require(stats_sp["e_prime"] == 0, f"Negative control G(100,0.1) did not exhaust: {stats_sp}")
        adj_adv = [set() for _ in range(255)]
        for i in range(200):
            for j in range(i + 1, 200):
                adj_adv[i].add(j); adj_adv[j].add(i)
        for i in range(198, 248):
            for j in range(i + 1, 248):
                adj_adv[i].add(j); adj_adv[j].add(i)
        for i in range(248, 255):
            for j in range(3):
                adj_adv[i].add(j); adj_adv[j].add(i)
        _, _, stats_adv = matrix_codegree_deletion_stdlib(255, adj_adv, M=4, eps=(2, 5))

    require(stats_adv["m"] == 21145 and stats_adv["m1"] == 21 and stats_adv["m2"] == 96
            and stats_adv["e_prime"] == 21028,
            f"Adversarial control mismatch: {stats_adv}")

    print(f"  PASS: U^+(4,2,1) embedded via Theorem 2 (k=3) on n={n}, m={m} > {thresh:.1f}; "
          f"adversarial control exact match (m1=21, m2=96, e'=21028); negative control exhausted.")


def main():
    t0 = time.time()
    verify_g2c_independently()
    verify_theorem2_u_plus_4_2_1()
    dt = time.time() - t0
    print(f"ALL INDEPENDENT VERIFICATIONS PASSED in {dt:.2f}s.")


if __name__ == "__main__":
    main()
