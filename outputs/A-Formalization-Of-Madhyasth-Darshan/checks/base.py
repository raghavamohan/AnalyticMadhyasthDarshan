"""Checks on the base of the model, its first example and what belongs to no single part.

Belongs to the book "A Formalization of Madhyasth Darshan" (Appendix C.1).

Every check is small and exhaustive where that is feasible. Run:  python base.py      (about twenty seconds)
Needs numpy, scipy, networkx, sympy.
"""
import itertools
import random
import sys
from fractions import Fraction

import networkx as nx
import numpy as np
import sympy as sp
from scipy.optimize import linprog
from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.free_groups import free_group

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261224)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append(ok)
    print(("PASS  " if ok else "FAIL  ") + name + (("  |  " + detail) if detail else ""))


# ---------------------------------------------------------------- 1. the triad
def group_tables(n):
    els = range(n)
    for flat in itertools.product(els, repeat=n * n):
        op = lambda a, b: flat[a * n + b]
        ids = [e for e in els if all(op(e, x) == x == op(x, e) for x in els)]
        if len(ids) != 1:
            continue
        e = ids[0]
        if not all(any(op(x, y) == e == op(y, x) for y in els) for x in els):
            continue
        if all(op(op(a, b), c) == op(a, op(b, c)) for a in els for b in els for c in els):
            yield e, op


tables = [(e, {(a, b): op(a, b) for a in range(3) for b in range(3)}) for e, op in group_tables(3)]
ok = len(tables) == 3
for e, t in tables:
    others = [x for x in range(3) if x != e]
    ok &= t[(others[0], others[0])] == others[1] and t[(others[1], others[1])] == others[0]
    ok &= not any(t[(x, x)] == x for x in others)
report("1  Every group on three elements forces x*x = the other one, and no idempotent but the identity",
       ok, f"{len(tables)} labelled tables, one group up to relabelling")

e_, f_, h_ = sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]]), sp.Matrix([[1, 0], [0, -1]])
br = lambda a, b: a * b - b * a
report("1b Ladder triad sl(2): the third element is made from the other two and is moved by them",
       br(e_, f_) == h_ and br(h_, e_) == 2 * e_ and br(h_, f_) == -2 * f_, "[e,f]=h, [h,e]=2e, [h,f]=-2f")

# ---------------------------------------------------------------- 2. the counts
divs = [d for d in range(1, 123) if 122 % d == 0]
counts = {"atma": 2, "buddhi": 4, "chitta": 16, "vritti": 36, "mun": 64}
report("2  Lagrange: which faculty counts could be subgroup orders in a group of 122",
       divs == [1, 2, 61, 122] and [k for k, c in counts.items() if c in divs] == ["atma"],
       f"divisors {divs}; sum of counts {sum(counts.values())}")
report("2b Shell sizes 2n^2 from angular-momentum counting",
       [2 * sum(2 * l + 1 for l in range(n)) for n in range(1, 5)] == [2, 8, 18, 32]
       and sum([2, 8, 18, 32]) == 60 and 1 + 60 == 61, "2+8+18+32 = 60; with the centre 61")

# ---------------------------------------------------------------- 3. what is group-like in a process
STATES = ("A", "B", "X", "J")  # material, biological, excited material, complete


def as_map(**kw):
    return tuple(STATES.index(kw.get(s, s)) for s in STATES)


def compose(f, g):  # first f, then g
    return tuple(g[f[i]] for i in range(len(f)))


def monoid(gens):
    one = tuple(range(len(STATES)))
    seen, todo = {one}, [one]
    while todo:
        x = todo.pop()
        for g in gens:
            y = compose(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def subgroup_sizes(M):
    out = []
    for e in M:
        if compose(e, e) != e:
            continue
        local = {compose(compose(e, x), e) for x in M}
        out.append(sum(any(compose(x, y) == e == compose(y, x) for y in local) for x in local))
    return sorted(out)


turn = as_map(A="B", B="A")
regulate = as_map(X="A")
complete = as_map(A="J")
sizes = {n: subgroup_sizes(monoid(g)) for n, g in
         dict(turn=[turn], regulate=[regulate], complete=[complete], all=[turn, regulate, complete]).items()}
report("3  Only the cycle carries a group; regulation and completion are group-free",
       max(sizes["turn"]) == 2 and max(sizes["regulate"]) == 1 and max(sizes["complete"]) == 1,
       f"largest subgroup: cycle {max(sizes['turn'])}, regulation {max(sizes['regulate'])}, "
       f"completion {max(sizes['complete'])}, all together {max(sizes['all'])} in a monoid of "
       f"{len(monoid([turn, regulate, complete]))}")

# ---------------------------------------------------------------- 4. return through a goal
NODES = range(4)
PAIRS = [(i, j) for i in NODES for j in NODES if i != j]
agree = total = 0
circ_ok = circ_total = 0
for mask in range(1 << len(PAIRS)):
    E = [p for k, p in enumerate(PAIRS) if mask >> k & 1]
    G = nx.DiGraph()
    G.add_nodes_from(NODES)
    G.add_edges_from(E)
    reach = {v: nx.descendants(G, v) | {v} for v in NODES}
    through_goal = any(all(g in reach[p] and p in reach[g] for p in NODES) for g in NODES)
    total += 1
    agree += through_goal == nx.is_strongly_connected(G)
    if E:
        on_cycles = all(i in reach[j] for i, j in E)
        B = np.zeros((4, len(E)))
        for c, (i, j) in enumerate(E):
            B[i, c] -= 1
            B[j, c] += 1
        r = linprog(np.zeros(len(E)), A_eq=B, b_eq=np.zeros(4), bounds=[(1, None)] * len(E), method="highs")
        circ_total += 1
        circ_ok += (r.status == 0) == on_cycles
report("4  'From any point to the goal and back' is the same as 'every point reaches every point'",
       agree == total, f"all {total} directed graphs on four points")
report("5  A steady round through every change exists exactly when every change lies on a cycle",
       circ_ok == circ_total, f"all {circ_total} non-empty directed graphs on four points")


# ---------------------------------------------------------------- 6. ongoing + finite => cyclical
def explore(pre, post, m0, cap=14, limit=600):
    seen, todo, edges = {m0: 0}, [m0], []
    while todo:
        m = todo.pop()
        for t in range(len(pre)):
            if all(m[p] >= pre[t][p] for p in range(len(m))):
                n = tuple(m[p] - pre[t][p] + post[t][p] for p in range(len(m)))
                if max(n) > cap or len(seen) > limit:
                    return None
                if n not in seen:
                    seen[n] = len(seen)
                    todo.append(n)
                edges.append((m, n, t))
    return seen, edges


def random_net(conserving):
    P, T = 3, 3
    pre, post = [], []
    for _ in range(T):
        if conserving:  # as many units out as in, so the stock is finite by construction
            n = random.choice((1, 1, 2))
            a, b = [0] * P, [0] * P
            for _ in range(n):
                a[random.randrange(P)] += 1
                b[random.randrange(P)] += 1
        else:
            a = [random.choice((0, 0, 1, 1, 2)) for _ in range(P)]
            b = [random.choice((0, 0, 1, 1, 2)) for _ in range(P)]
        pre.append(a)
        post.append(b)
    return pre, post


found = bad = 0
for trial in range(40000):
    P, T = 3, 3
    pre, post = random_net(conserving=trial % 2 == 0)
    if any(sum(x) == 0 for x in pre) or any(a == b for a, b in zip(pre, post)):
        continue
    m0 = tuple(random.randint(0, 3) for _ in range(P))
    res = explore(pre, post, m0)
    if res is None:
        continue
    seen, edges = res
    G = nx.MultiDiGraph()
    G.add_nodes_from(seen)
    for a, b, t in edges:
        G.add_edge(a, b, t=t)
    live = True
    for c in nx.strongly_connected_components(G):
        if all(b in c for a in c for b in G.successors(a)):
            live &= {d["t"] for a, b, d in G.edges(c, data=True)} == set(range(T))
    if not live:
        continue
    found += 1
    C = np.array(post).T - np.array(pre).T
    r = linprog(np.zeros(T), A_eq=C, b_eq=np.zeros(P), bounds=[(1, None)] * T, method="highs")
    bad += r.status != 0
report("6  Finite stock + every change always able to recur  =>  a round that uses every change and returns",
       found > 500 and bad == 0, f"{found} live and bounded random networks, {bad} exceptions")


# ---------------------------------------------------------------- 7. atoms that give and take particles
def atoms_one_number(k, full, lo, hi):
    """States: tuples of particle counts. One particle moves between two incomplete atoms."""
    states = [s for s in itertools.product(range(lo, hi + 1), repeat=k)]
    G = nx.DiGraph()
    for s in states:
        for i in range(k):
            for j in range(k):
                if i == j or s[i] == full or s[j] == full:
                    continue
                if s[i] - 1 < lo or s[j] + 1 > hi:
                    continue
                t = list(s)
                t[i] -= 1
                t[j] += 1
                G.add_edge(s, tuple(t), t1=(t[i] == full) + (t[j] == full))
    return G


G = atoms_one_number(3, 4, 2, 7)
comp_of = {}
for idx, c in enumerate(nx.strongly_connected_components(G)):
    for s in c:
        comp_of[s] = idx
t1_edges = [(a, b) for a, b, d in G.edges(data=True) if d["t1"]]
report("7  Completion never lies on a cycle, so a finite stock allows only finitely many completions",
       all(comp_of[a] != comp_of[b] for a, b in t1_edges)
       and all(sum(x == 4 for x in b) >= sum(x == 4 for x in a) for a, b in G.edges),
       f"{G.number_of_nodes()} states, {len(t1_edges)} completion steps")
jump = any(a[i] < 4 < b for a in G for i in range(3) for b in {s[i] for s in nx.descendants(G, a)})
report("7b If kind is ONE number and steps are single particles, no atom passes from hungry to overfull",
       not jump, "every path meets the complete number and stops there")
full2 = (5, 5)
Q = nx.DiGraph()
for c in range(1, 10):
    for o in range(1, c + 1):
        for d in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            n = (c + d[0], o + d[1])
            if (c, o) != full2 and 1 <= n[1] <= n[0] <= 9:
                Q.add_edge((c, o), n)
path = nx.shortest_path(Q, (3, 3), (6, 6))
report("7c If kind is a PAIR (nucleus, orbits) with nucleus >= orbits, it can",
       full2 not in path, " -> ".join(map(str, path)))

runs_ok = True
for s0 in itertools.product(range(2, 8), repeat=4):
    s = list(s0)
    D = sum(abs(x - 4) for x in s)
    while True:
        give = [i for i in range(4) if s[i] > 4]
        take = [i for i in range(4) if s[i] < 4]
        if not (give and take):
            break
        s[random.choice(give)] -= 1
        s[random.choice(take)] += 1
        D2 = sum(abs(x - 4) for x in s)
        runs_ok &= D2 == D - 2
        D = D2
    runs_ok &= sum(s) == sum(s0) and not (max(s) > 4 and min(s) < 4)
report("7d Overfull gives, hungry takes: distance from completeness falls by 2 each time, then stops",
       runs_ok, "all 1296 starts with four atoms; an unfed stock runs down")

# ---------------------------------------------------------------- 8. exchange free of profit and loss
def ratios(G, v):
    return {(a, b): Fraction(v[a], v[b]) for a, b in G.edges}


def rate(r, a, b):
    return r[(a, b)] if (a, b) in r else 1 / r[(b, a)]


def loop_products(G, r):
    out = []
    for cyc in nx.cycle_basis(G):
        p = Fraction(1)
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p *= rate(r, a, b)
        out.append(p)
    return out


def recover(G, r):
    v = {next(iter(G)): Fraction(1)}
    for a, b in nx.bfs_edges(G, next(iter(G))):
        v[b] = v[a] / rate(r, a, b)
    return v if all(rate(r, a, b) == v[a] / v[b] for a, b in G.edges) else None


ok8 = ok8b = ok8c = ok8d = True
loops_seen = bridges_seen = 0
for _ in range(400):
    n = random.randint(4, 9)
    G = nx.gnp_random_graph(n, 0.45, seed=random.randrange(10**9))
    if not nx.is_connected(G):
        continue
    v = {x: random.randint(1, 40) for x in G}
    r = ratios(G, v)
    ok8 &= all(p == 1 for p in loop_products(G, r)) and recover(G, r) is not None
    w = recover(G, r)
    ok8d &= len({Fraction(v[x]) / w[x] for x in G}) == 1
    bridges = {frozenset(b) for b in nx.bridges(G)}
    edge = random.choice(list(G.edges))
    r2 = dict(r)
    r2[edge] *= Fraction(11, 10)
    if frozenset(edge) in bridges:
        bridges_seen += 1
        ok8c &= recover(G, r2) is not None
    else:
        loops_seen += 1
        ok8b &= recover(G, r2) is None and any(p != 1 for p in loop_products(G, r2))
report("8  No gain round any loop  <=>  one value measure fits every exchange", ok8, "random trading networks, exact fractions")
report("8b A ten per cent profit on a trade inside a loop always shows up", ok8b, f"{loops_seen} cases")
report("8c The same profit on a trade outside every loop never shows up", ok8c, f"{bridges_seen} cases")
report("8d The measure is fixed only up to one common scale", ok8d)

path5 = nx.path_graph(5)
tri = nx.cycle_graph(3)
ok9 = all(recover(path5, {e: Fraction(random.randint(1, 99), random.randint(1, 99)) for e in path5.edges}) is not None
          for _ in range(500))
tri_fail = sum(recover(tri, {e: Fraction(random.randint(1, 99), random.randint(1, 99)) for e in tri.edges}) is None
               for _ in range(500))
report("9  Five faculties in a line: four neighbour agreements always join up; a loop of three usually does not",
       ok9 and tri_fail > 450, f"line 500/500 join; loop fails {tri_fail}/500")

# ---------------------------------------------------------------- 10. the four orders
def classes(edges):
    G = nx.DiGraph(edges)
    G.add_nodes_from("MBAK")
    return sorted("".join(sorted(c, key="MBAK".index)) for c in nx.strongly_connected_components(G))


nature = [("M", "B"), ("B", "A"), ("M", "K"), ("B", "K"), ("A", "K"), ("B", "M"), ("A", "M")]
report("10 Support among the orders: without a human return, two classes; any one return arrow gives one",
       classes(nature) == ["K", "MBA"] and all(classes(nature + [("K", x)]) == ["MBAK"] for x in "MBA"),
       f"before {classes(nature)}; after {classes(nature + [('K', 'M')])}")

SPECIES = ["M", "B", "A", "H", "G", "W"]
RX = {
    "seed growth": ({"M": 1, "B": 1}, {"B": 2}),
    "plant decay": ({"B": 1}, {"M": 1}),
    "species growth": ({"B": 1, "A": 1}, {"A": 2}),
    "animal decay": ({"A": 1}, {"M": 1}),
    "human body": ({"B": 1, "H": 1}, {"H": 2}),
    "human decay": ({"H": 1}, {"M": 1}),
    "production": ({"M": 1, "H": 1}, {"G": 1, "H": 1}),
    "use": ({"G": 1}, {"W": 1}),
}
RETURN = {"return": ({"W": 1}, {"M": 1})}


def organisations(rx):
    out = []
    for k in range(len(SPECIES) + 1):
        for S in itertools.combinations(SPECIES, k):
            act = [(a, b) for a, b in rx.values() if set(a) <= set(S)]
            if any(not set(b) <= set(S) for a, b in act):
                continue  # not closed
            if act:
                N = np.array([[b.get(s, 0) - a.get(s, 0) for a, b in act] for s in S], float)
                r = linprog(np.zeros(len(act)), A_ub=-N, b_ub=np.zeros(len(S)),
                            bounds=[(1, None)] * len(act), method="highs")
                if r.status != 0:
                    continue  # not self-maintaining
            out.append("".join(S) or "-")
    return out


without, with_ = organisations(RX), organisations({**RX, **RETURN})
report("11 In a small four-order network no self-maintaining set contains the human order unless matter is returned",
       not any("H" in o for o in without) and [o for o in with_ if "H" in o] == ["MBHGW", "MBAHGW"]
       and all(o in without and o in with_ for o in ("M", "MB", "MBA")),
       f"no return: {without}; with return: {with_}")

# ---------------------------------------------------------------- 12. independence
cyc = nx.DiGraph([("A", "B"), ("B", "A"), ("A", "J")])
rev = nx.DiGraph([("A", "B"), ("B", "A"), ("A", "J"), ("J", "A")])
report("12 One-wayness is an independent assumption: the same network with a way back is equally consistent",
       nx.number_strongly_connected_components(cyc) == 2 and nx.number_strongly_connected_components(rev) == 1,
       "classes 2 with it, 1 without it")

# ---------------------------------------------------------------- 13. correspondences
ok13 = True
for _ in range(1500):
    S = nx.gnp_random_graph(5, 0.3, seed=random.randrange(10**9), directed=True)
    T = nx.gnp_random_graph(4, 0.45, seed=random.randrange(10**9), directed=True)
    Tr = nx.transitive_closure(T, reflexive=True)
    h = {x: random.randrange(4) for x in S}
    if not all(Tr.has_edge(h[a], h[b]) for a, b in S.edges):
        continue
    for a in S:
        for b in nx.descendants(S, a):
            ok13 &= Tr.has_edge(h[a], h[b])
one_way, looped = nx.DiGraph([(0, 1)]), nx.DiGraph([(0, 1), (1, 0)])
report("13 A structure-preserving map carries paths forward; a return path in the image refutes nothing by itself",
       ok13 and not nx.has_path(one_way, 1, 0) and nx.has_path(looped, 1, 0))

# ---------------------------------------------------------------- 14. any two of effort, motion, result give the third
F, eff, mot = free_group("eff, mot")
res = eff * mot
ordered = FpGroup(F, [mot * res * eff**-1, res * eff * mot**-1])
unordered = FpGroup(F, [mot * res * eff**-1, res * eff * mot**-1, eff * mot * eff**-1 * mot**-1])
qi, qj = sp.Matrix([[sp.I, 0], [0, -sp.I]]), sp.Matrix([[0, 1], [-1, 0]])
qk = qi * qj
EMR = "EMR"
third = lambda a, b: next(x for x in EMR if x not in (a, b))
closed = []
for sq in itertools.product(EMR, repeat=3):
    op = lambda a, b: sq[EMR.index(a)] if a == b else third(a, b)
    if all(len({op(a, b) for b in EMR}) == 3 for a in EMR):
        closed.append((sq, all(op(op(a, b), c) == op(a, op(b, c)) for a in EMR for b in EMR for c in EMR)))
report("14 'Any two of effort, motion, result give the third', read as a group law, forces 8 elements, or 4 if order is ignored",
       ordered.order() == 8 and unordered.order() == 4
       and qj * qk == qi and qk * qi == qj and qi * qi == qj * qj == qk * qk == -sp.eye(2),
       "quaternion group, Klein four-group; effort repeated four times returns to the start")
report("14b The three alone never form a group; the one table with 'any two fix the third' is not associative",
       closed == [(("E", "M", "R"), False)])

# ---------------------------------------------------------------- 15. regulation as a common return
ok15 = True
for size in (2, 3, 4):
    for r in itertools.product(range(size), repeat=size):  # r[x] = state reached from x under regulation
        if all(r[r[x]] == r[x] for x in range(size)) and len(set(r)) == 1:
            ok15 &= sorted(r) != list(range(size))          # one common natural state: never a permutation
        if sorted(r) == list(range(size)) and all(r[r[x]] == r[x] for x in range(size)):
            ok15 &= r == tuple(range(size))                 # a reversible reset does nothing at all
report("15 A step that brings every disturbed state to one natural state cannot be undone; a reversible reset does nothing",
       ok15, "all maps on 2, 3 and 4 states")

# ---------------------------------------------------------------- 16. jeevan as a fixed part whose activity gates changes
BASE = {k: v for k, v in RX.items() if k != "human body"}
J_IDLE = {"human body": ({"B": 1, "H": 1, "J": 1}, {"H": 2, "J": 1})}
J_FULL = {**J_IDLE, "return": ({"W": 1, "H": 1, "J": 1}, {"M": 1, "H": 1, "J": 1})}


def keeps_going(rx, S):
    act = [(a, b) for a, b in rx.values() if set(a) <= set(S)]
    if any(not set(b) <= set(S) for a, b in act):
        return False
    N = np.array([[b.get(s, 0) - a.get(s, 0) for a, b in act] for s in S], float)
    return linprog(np.zeros(len(act)), A_ub=-N, b_ub=np.zeros(len(S)),
                   bounds=[(1, None)] * len(act), method="highs").status == 0


ALL = SPECIES + ["J"]
sets = [S for k in range(len(ALL) + 1) for S in itertools.combinations(ALL, k) if {"H", "J"} <= set(S)]
idle = ["".join(S) for S in sets if keeps_going({**BASE, **J_IDLE}, S)]
full = ["".join(S) for S in sets if keeps_going({**BASE, **J_FULL}, S)]
j_fixed = all(b.get("J", 0) == a.get("J", 0) for a, b in {**BASE, **J_FULL}.values())
mass = all(sum(v for k, v in a.items() if k != "J") == sum(v for k, v in b.items() if k != "J")
           for a, b in {**BASE, **J_FULL}.values() if "J" in a)
report("16 A part that is never changed can still decide whether the whole keeps going, by which changes it enables",
       j_fixed and mass and idle == [] and full == ["MBHGWJ", "MBAHGWJ"], f"partly active: {idle}; fully active: {full}")

# ---------------------------------------------------------------- 17. what is never altered in any respect cannot act
np.random.seed(20261224)


def reduced_control(U, a, b):
    psi = (U @ np.kron(a, b)).reshape(2, 2)
    return psi @ psi.conj().T


def ket():
    v = np.random.normal(size=2) + 1j * np.random.normal(size=2)
    return v / np.linalg.norm(v)


CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex)
zero, one = np.eye(2, dtype=complex)
definite = all(np.allclose(reduced_control(CNOT, c, b), np.outer(c, c.conj())) for c in (zero, one) for b in (ket() for _ in range(200)))
acts = np.allclose(CNOT @ np.kron(one, zero), np.kron(one, one)) and np.allclose(CNOT @ np.kron(zero, zero), np.kron(zero, zero))
plus = (zero + one) / np.sqrt(2)
disturbed = not np.allclose(reduced_control(CNOT, plus, zero), np.outer(plus, plus.conj()))
report("17 Controlled gate: the control's setting never changes though it decides the outcome, but the control is disturbed in other respects",
       definite and acts and disturbed)

# ---------------------------------------------------------------- 18. loop condition and flow
def ring_flow(k_fwd, k_back):
    n = len(k_fwd)
    Q = np.zeros((n, n))
    for i in range(n):
        j = (i + 1) % n
        Q[j, i] += k_fwd[i]
        Q[i, i] -= k_fwd[i]
        Q[i, j] += k_back[i]
        Q[j, j] -= k_back[i]
    p = np.linalg.lstsq(np.vstack([Q, np.ones(n)]), np.r_[np.zeros(n), 1], rcond=None)[0]
    return p[0] * k_fwd[0] - p[1] * k_back[0]


still = turning = 0
for _ in range(500):
    kf, kb = np.random.uniform(0.2, 5, 3), np.random.uniform(0.2, 5, 3)
    turning += abs(ring_flow(kf, kb)) > 1e-9 and np.sign(ring_flow(kf, kb)) == np.sign(np.prod(kf) - np.prod(kb))
    kb = kb * (np.prod(kf) / np.prod(kb)) ** (1 / 3)
    still += abs(ring_flow(kf, kb)) < 1e-9
report("18 Three-state ring: rates that balance round the loop give no net circulation; a driven loop turns",
       still == turning == 500, "500 random rings each way")

# ---------------------------------------------------------------- 19. three statements about atoms that do not fit together
N = 40
steps = ((1, 0), (0, 1), (-1, 0), (0, -1))
entries = [((c, o), (c + dc, o + do)) for c in range(1, N) for o in range(1, c + 1) for dc, do in steps
           if c + dc == 1 and o + do >= 4]
entries_free = [((c, o), (c + dc, o + do)) for c in range(1, N) for o in range(1, N) for dc, do in steps
                if c + dc == 1 and 4 <= o + do < N and not (c == 1 and o >= 4)]
report("19 Centre never fewer than orbits (KD 56) + one particle at jeevan's centre (AVD 118) + four occupied orbits (MVD 78): "
       "no single-particle step reaches completeness", entries == [] and len(entries_free) > 0,
       f"0 steps in under the rule, {len(entries_free)} without it (counts up to {N - 1})")

# ================================================================ second part: person, units, knowledge, society
random.seed(20261225)
rng = np.random.default_rng(20261225)


# ---------------------------------------------------------------- 20. a line in which each member follows its neighbour
def strains(lead, start):
    """Each follower takes, one step later, the state of the one it follows. Strain = neighbouring pairs that differ."""
    z, out = list(start), []
    for t in range(1, len(lead)):
        z = [lead[t - 1]] + z[:-1]
        line = [lead[t]] + z
        out.append(sum(a != b for a, b in zip(line, line[1:])))
    return out


FOLLOWERS = 5
ok20 = True
for states, steps_ in ((2, 8), (3, 7)):
    for lead in itertools.product(range(states), repeat=steps_):
        for start in itertools.product(range(states), repeat=3):
            s = strains(lead, start + (start[0],) * 2)
            ok20 &= all(s[t - 1] == sum(lead[t - j] != lead[t - j - 1] for j in range(FOLLOWERS))
                        for t in range(FOLLOWERS, steps_))
report("20 Where each member of a line follows its neighbour, strain = how often the lead changed in the last five steps",
       ok20, "five followers; every course of the lead over 2 states (8 steps) and 3 states (7 steps)")
ok20b = all(v == 0 for states in (2, 3, 4) for start in itertools.product(range(states), repeat=FOLLOWERS)
            for c in range(states) for v in strains([c] * 12, start)[FOLLOWERS - 1:])
report("20b Under a lead that does not change, all strain is gone after five steps and never returns", ok20b,
       "every start over 2, 3 and 4 states")
rows20 = []
for p in (0.5, 0.1, 0.02):
    change = rng.random(200000) < p
    s = strains(list(np.cumsum(change) % 7), [0] * FOLLOWERS)
    rows20.append((p, float(np.mean(s[FOLLOWERS:])), float(change.mean()) * FOLLOWERS))
report("20c Average strain = how often the lead changes x the length of the line", all(abs(a - b) < .02 for _, a, b in rows20),
       "; ".join(f"rate {p}: {a:.2f}, formula {b:.2f}" for p, a, b in rows20))

# ---------------------------------------------------------------- 21. four joints that close in order
patterns = [p for p in itertools.product((0, 1), repeat=4) if all(p[i] >= p[i + 1] for i in range(3))]
report("21 If each joint needs the one before it, 5 of the 16 patterns of four joints are open", len(patterns) == 5)


def maps_from(gens):
    one = tuple(range(len(gens[0])))
    seen, todo = {one}, [one]
    while todo:
        x = todo.pop()
        for g in gens:
            y = compose(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


up = [tuple(i + 1 if i == k else i for i in range(5)) for k in range(4)]
down = [tuple(i - 1 if i == k else i for i in range(5)) for k in range(1, 5)]
joins, both_ways = maps_from(up), maps_from(up + down)
report("21b Steps that join one joint more make 42 maps of the five levels; with lapses there are 126; neither set holds a group",
       (len(joins), len(both_ways)) == (42, 126) and max(subgroup_sizes(joins)) == max(subgroup_sizes(both_ways)) == 1)
in_order = [p for p in itertools.permutations(range(4)) if all(p[i] < p[i + 1] for i in range(3))]
report("21c Four joints and four sizes, each in its order, can be matched in one way only", len(in_order) == 1, "1 of 24")


# ---------------------------------------------------------------- 22. acting on a partial view
def partitions(n):
    def rec(i, blocks):
        if i == n:
            yield tuple(blocks)
            return
        for b in range(max(blocks, default=-1) + 2):
            yield from rec(i + 1, blocks + [b])
    yield from rec(0, [])


ok22 = ok22b = True
pairs22 = allowed = 0
for n in range(1, 6):
    perms = list(itertools.permutations(range(n)))
    keeps = {V: {p for p in perms if all(V[p[i]] == V[i] for i in range(n))} for V in partitions(n)}
    for V in keeps:                                                       # V: what is seen. T: what it is right to do.
        for T in keeps:
            rule = all(T[i] == T[j] for i in range(n) for j in range(n) if V[i] == V[j])
            ok22 &= rule == (keeps[V] <= keeps[T])
            pairs22 += 1
            allowed += rule
            both = tuple(zip(V, T))                                       # seeing a second side as well
            finer = {p for p in perms if all(both[p[i]] == both[i] for i in range(n))}
            ok22b &= finer <= keeps[V] and len(keeps[V]) % len(finer) == 0
report("22 A right rule exists on a view  <=>  every exchange the view does not notice makes no difference to what is right",
       ok22, f"every view and every right treatment of up to five units: {pairs22} pairs, {allowed} allow a right rule")
report("22b Each further side that is seen shrinks the group of unnoticed exchanges or leaves it as it was", ok22b)
ok22c = True
for a, b in itertools.permutations(range(9), 2):
    for v in range(-2, 12):
        over, under = max(v - a, v - b) > 0, min(v - a, v - b) < 0
        ok22c &= (over or under) and (not min(a, b) < v < max(a, b) or (over and under))
report("22c One value for two units of unequal worth is too much for one or too little for the other", ok22c)

# ---------------------------------------------------------------- 23, 24. the four sides and the three conditions, read off a network
NATURE = {
    "seed growth": ({"M": 1, "B": 1}, {"B": 2}), "plant decay": ({"B": 1}, {"M": 1}),
    "species growth": ({"B": 1, "A": 1}, {"A": 2}), "animal decay": ({"A": 1}, {"M": 1})}
BIRTH = {"birth from L": ({"B": 1, "L": 1}, {"L": 2}), "birth from K": ({"B": 1, "K": 1}, {"K": 2})}
UNTAUGHT = {**BIRTH, "birth from K": ({"B": 1, "K": 1}, {"K": 1, "L": 1})}   # what is born does not know
LIVING = {
    "death of L": ({"L": 1}, {"M": 1}), "death of K": ({"K": 1}, {"M": 1}),
    "production by L": ({"M": 1, "L": 1}, {"G": 1, "L": 1}), "production by K": ({"M": 1, "K": 1}, {"G": 1, "K": 1}),
    "use": ({"G": 1}, {"W": 1})}
GIVE_BACK = {"return, open to K only": ({"W": 1, "K": 1}, {"M": 1, "K": 1})}
SMALL = {**NATURE, **BIRTH, **LIVING, **GIVE_BACK}


def three_conditions(S, rx):
    act = [(a, b) for a, b in rx.values() if set(a) <= set(S)]
    law = all(set(b) <= set(S) for a, b in act)                           # nothing outside the set is ever made
    made = {s for a, b in act for s in b if b[s] > a.get(s, 0)}
    used = {s for a, b in act for s in a if a[s] > b.get(s, 0)}
    return law, used <= made, keeps_going(rx, S)                          # regulation: what is used is also made; balance: all at once


change_of = {u: {tuple(tuple(sorted(("P" if s == u else s, c) for s, c in side.items())) for side in (a, b))
                 for a, b in SMALL.values() if u in a} for u in "LK"}
with_L, with_K = keeps_going(SMALL, tuple("MBALGW")), keeps_going(SMALL, tuple("MBAKGW"))
report("23 Two people alike in form and in every change but one: only the whole network shows which of them keeps the rest going",
       len(change_of["L"] & change_of["K"]) == 3 and len(change_of["K"] - change_of["L"]) == 1 and with_K and not with_L,
       f"3 changes shared, 1 more open to K; everything kept up with L: {with_L}, with K: {with_K}")
cond = {n: three_conditions(tuple(S), SMALL) for n, S in (("nature", "MBA"), ("with L", "MBALGW"), ("with K", "MBAKGW"))}
report("24 Law, regulation, balance: all three in nature; balance fails with people who return nothing; all three again with return",
       cond["nature"] == cond["with K"] == (True, True, True) and cond["with L"][0] and not cond["with L"][2], str(cond))

# ---------------------------------------------------------------- 25. conduct from knowledge of the whole and of oneself
def can_act_rightly(see):
    known = {}
    for need, who, me in itertools.product((True, False), "LK", "LK"):    # is a return needed, who can make it, who am I
        right = "return" if need and who == me else "none"
        if known.setdefault(see(need, who, me), right) != right:
            return False
    return True


got = (can_act_rightly(lambda n, w, m: (n, w, m)), can_act_rightly(lambda n, w, m: (n, w)), can_act_rightly(lambda n, w, m: m))
report("25 The right act follows from the whole together with one's own place in it, and from neither alone", got == (True, False, False))


# ---------------------------------------------------------------- 26. one good distance from two opposite pulls
def settles(x):
    for _ in range(20000):
        x += 1e-2 * (2 / x ** 3 - 1 / x ** 2)
    return x


ends = [settles(x) for x in (1.2, 1.6, 2.0, 3.0, 4.0)]
report("26 A push that falls off faster than the pull gives one good distance, regained from nearer and from farther",
       max(abs(e - 2) for e in ends) < .01, "from 1.2, 1.6, 3 and 4 back to 2")

# ---------------------------------------------------------------- 27. what words can and cannot fix
THINGS, NAMES = range(4), "abcd"


def rand_sentence(depth, bound):
    """A random first-order sentence over one relation R, equality and four names."""
    if depth == 0:
        t = lambda: random.choice(list(NAMES) + list(bound) * 2)
        return (random.choice(("R", "R", "R", "=")), t(), t())
    k = random.choice(("not", "and", "or", "all", "some", "all", "some"))
    if k == "not" or (k in ("all", "some") and len(bound) == 3):
        return ("not", rand_sentence(depth - 1, bound))
    if k in ("and", "or"):
        return (k, rand_sentence(depth - 1, bound), rand_sentence(depth - 1, bound))
    v = "xyz"[len(bound)]
    return (k, v, rand_sentence(depth - 1, bound + v))


def true(s, R, env):
    k = s[0]
    if k == "R":
        return (env[s[1]], env[s[2]]) in R
    if k == "=":
        return env[s[1]] == env[s[2]]
    if k == "not":
        return not true(s[1], R, env)
    if k in ("and", "or"):
        return (all if k == "and" else any)(true(x, R, env) for x in s[1:])
    return (all if k == "all" else any)(true(s[2], R, {**env, s[1]: t}) for t in THINGS)


sentences = [rand_sentence(d, "") for d in range(6) for _ in range(120)]
round4 = {(0, 1), (1, 2), (2, 3), (3, 0)}                                  # a round of four, each supporting the next
base = [true(s, round4, dict(zip(NAMES, THINGS))) for s in sentences]
ok27, readings = True, []
for p in itertools.permutations(THINGS):
    env = {n: p[t] for n, t in zip(NAMES, THINGS)}
    ok27 &= [true(s, {(p[a], p[b]) for a, b in round4}, env) for s in sentences] == base
    if [true(s, round4, env) for s in sentences] == base:
        readings.append(p)
group27 = all(tuple(a[b[i]] for i in THINGS) in readings for a in readings for b in readings)
report("27 Exchange the things and carry the relation along: every sentence keeps its truth value", ok27,
       f"24 exchanges, {len(sentences)} random sentences")
report("27b With the world held fixed, 24 readings of four names shrink to 4, which form a group; recognising one thing itself leaves 1",
       len(readings) == 4 and group27 and sum(p[0] == 0 for p in readings) == 1)


def shared_bits(pxy):
    px, py = pxy.sum(1, keepdims=True), pxy.sum(0, keepdims=True)
    m = pxy > 0
    return float((pxy[m] * np.log2(pxy[m] / (px @ py)[m])).sum())


gain, look = -9.0, []
for _ in range(4000):
    n, k, l, y = rng.integers(2, 6, 4)
    px = rng.dirichlet(np.ones(n))
    pxs = px[:, None] * rng.dirichlet(np.ones(k) * rng.choice([.2, 1, 3]), n)          # thing and sign
    made_from_sign = rng.dirichlet(np.ones(l) * rng.choice([.2, 1, 3]), k)
    own_look = rng.dirichlet(np.ones(y), n)
    gain = max(gain, shared_bits(pxs @ made_from_sign) - shared_bits(pxs))
    look.append(shared_bits((pxs[:, :, None] * own_look[:, None, :]).reshape(n, -1)) - shared_bits(pxs))
report("27c Whatever is made from signs alone tells no more about the thing than the signs did; an own look at the thing adds",
       gain < 1e-9 and min(look) > -1e-9 and np.mean(np.array(look) > 1e-6) > .99, "4,000 random cases")
open_ = all({r[x] for r in itertools.product((0, 1), repeat=5) if all(r[i] == a for i, a in zip(known, ans))} == {0, 1}
            for k in range(5) for known in itertools.combinations(range(5), k)
            for ans in itertools.product((0, 1), repeat=k) for x in range(5) if x not in known)
report("27d Any list of solved cases fits rules that disagree in every case not on the list", open_,
       "all lists over five situations with two possible answers")

# ---------------------------------------------------------------- 28. signs, study and knowers in the network
KINDS = ["M", "B", "A", "L", "K", "G", "S", "W"]                            # S: signs. K: knower. L: a person who does not yet know
CORE = {**NATURE, **UNTAUGHT, **LIVING, **GIVE_BACK}
SIGNS = {
    "writing by L": ({"M": 1, "L": 1}, {"S": 1, "L": 1}), "writing by K": ({"M": 1, "K": 1}, {"S": 1, "K": 1}),
    "copying": ({"M": 1, "S": 1, "L": 1}, {"S": 2, "L": 1}), "loss of signs": ({"S": 1}, {"W": 1})}
STUDY = {"study with a knower": ({"K": 1, "S": 1, "L": 1}, {"K": 2, "S": 1})}
BOOK = {"a book alone": ({"S": 1, "L": 1}, {"S": 1, "K": 1})}
EXPLORE = {"exploration": ({"L": 1}, {"K": 1})}
L_RETURNS = {"return, open to L as well": ({"W": 1, "L": 1}, {"M": 1, "L": 1})}
balanced = all(sum(a.values()) == sum(b.values()) for rx in (CORE, SIGNS, STUDY, BOOK, EXPLORE, L_RETURNS) for a, b in rx.values())


def with_people(rx):
    every = (S for k in range(len(KINDS) + 1) for S in itertools.combinations(KINDS, k))
    return ["".join(S) for S in every if {"L", "K"} & set(S) and keeps_going(rx, S)]


def closed_without_knower(rx):
    every = (S for k in range(len(KINDS) + 1) for S in itertools.combinations(KINDS, k))
    return ["".join(S) for S in every if {"L", "S"} <= set(S) and "K" not in S
            and all(set(b) <= set(S) for a, b in rx.values() if set(a) <= set(S))]


none, taught = with_people({**CORE, **SIGNS}), with_people({**CORE, **SIGNS, **STUDY})
both28 = with_people({**CORE, **SIGNS, **STUDY, **EXPLORE})
report("28 What is born does not know: without a step from L to K no lasting set has people in it, however freely signs are copied",
       balanced and with_people(CORE) == [] and none == [])
report("28b With study under a knower such sets exist, and every one of them contains knowers and signs",
       len(taught) > 0 and all("K" in x and "S" in x for x in taught) and len(both28) > 0, f"{taught}")
stuck = [closed_without_knower({**CORE, **SIGNS, **x}) for x in (STUDY, {**STUDY, **EXPLORE}, BOOK)]
report("28c Where study needs a knower, people with books and no knower stay without one; exploration would end that, and so would a book that sufficed",
       len(stuck[0]) > 0 and stuck[1] == stuck[2] == [], f"{stuck[0]}")
report("28d The result rests on return being open to K only: open it to L and people last without knowers",
       any("K" not in x for x in with_people({**CORE, **SIGNS, **L_RETURNS})))


# ---------------------------------------------------------------- 29. passing understanding on
def dies_out(m):
    q = 0.0
    for _ in range(200000):
        q, old = float(np.exp(m * (q - 1))), q
        if abs(q - old) < 1e-13:
            break
    return q


def simulated(m, runs=4000):
    gone = 0
    for _ in range(runs):
        n = 1
        for _ in range(400):
            n = rng.poisson(m * n)
            if n == 0 or n > 400:
                break
        gone += n == 0
    return gone / runs


rows29 = [(m, dies_out(m), simulated(m)) for m in (0.8, 1.0, 1.25, 1.5, 2.0)]
report("29 A line of knowers left to chance dies out for certain unless each brings more than one other to understanding on average",
       rows29[1][1] > .99 and all(q < .7 for m, q, s in rows29[2:]) and all(abs(q - s) < .03 for m, q, s in rows29),
       "; ".join(f"mean {m}: {q:.0%} (simulated {s:.0%})" for m, q, s in rows29))


def share_after(m, f, gens=20000):
    for _ in range(gens):
        f = 1 - float(np.exp(-m * f))
    return f


def share_simulated(m, f, people=20000, gens=150):
    tail = []
    for g in range(gens):
        reached = rng.integers(0, people, rng.poisson(m * f * people))      # whom the knowers of this generation reach
        f = len(np.unique(reached)) / people
        if g >= gens // 2:
            tail.append(f)
    return float(np.mean(tail))


rows29b = [(m, share_after(m, .01), share_simulated(m, .01)) for m in (0.9, 1.5, 2.0, 3.0, 10.0)]
need_for = {f: -float(np.log(1 - f)) / f for f in (.1, .5)}
report("29b In a population of fixed size the share of knowers has two lasting values: nobody, or a large share",
       rows29b[0][1] < 1e-9 and all(share_after(m, .99) - share_after(m, .01) < 1e-6 for m in (1.5, 2.0, 3.0, 10.0))
       and all(abs(a - b) < .02 for _, a, b in rows29b),
       "; ".join(f"mean {m}: {a:.0%}" for m, a, b in rows29b)
       + f"; a tenth needs exactly {need_for[.1]:.2f} each, a half {need_for[.5]:.2f}")


# ---------------------------------------------------------------- 30. a society that is to go on without end
def society(measure=True, surplus=True, even=True, giveback=True, gain_is="piled", seasons=20000, seed=1):
    """Four families. Matter is never made or lost: nature's stock + holdings + gains + waste stay constant."""
    rnd, families, need, capacity, reserve, bad, take = random.Random(seed), 4, 1.0, 1.5, 20.0, .1, .2
    held = [reserve if surplus else 0.0] * families
    stock, waste, pile = 1000.0 - sum(held), 0.0, 0.0
    for t in range(1, seasons + 1):
        for i in range(families):
            aim = need + (reserve - held[i] if surplus else 0.0) + (take * need if not even and i else 0.0)
            made = 0.0 if rnd.random() < bad else min(capacity, max(0.0, aim), stock)      # one season in ten fails
            stock, held[i] = stock - made, held[i] + made
        if not even:                                                                       # the first family takes from the rest
            for i in range(1, families):
                x = min(take * need, max(0.0, held[i]))
                held[i] -= x
                pile, waste = (pile + x, waste) if gain_is == "piled" else (pile, waste + x)
        for i in range(families):
            if held[i] + 1e-9 < need:
                return t
            held[i], waste = held[i] - need, waste + need
        if giveback:
            stock, waste = stock + waste, 0.0
        if stock <= 1e-9:
            return t
        assert abs(stock + waste + pile + sum(held) - 1000) < 1e-3
        need *= 1 if measure else 1.001
    return None


cases = {k: society(*k) for k in itertools.product((True, False), repeat=4)}
single = [cases[k] for k in ((False, True, True, True), (True, False, True, True), (True, True, False, True), (True, True, True, False))]
report("30 Four families with limited work and a fixed stock of matter: of 16 cases only the one with all four conditions is still going after 20,000 seasons",
       [k for k, v in cases.items() if v is None] == [(True,) * 4],
       "last season without a measure of need {}, without surplus {}, with gain piled up {}, with nothing given back {}".format(*single))
report("30b But uneven exchange can go on if the gain is used up: the accounts alone do not require fair exchange",
       all(society(even=False, gain_is="used", seed=s) is None for s in range(1, 6)), "five runs of 20,000 seasons")
report("30c Ten persons to a family and ten units to each further tier: 1,000 persons at the third tier, ten thousand million at the tenth",
       10 ** 3 == 1000 and 10 ** 10 == 10_000_000_000)


# ---------------------------------------------------------------- 31. building in stages that hold on their own
def work(parts, p):
    return ((1 - p) ** -parts - 1) / p                                    # expected steps to finish without falling apart


r31 = random.Random(7)
def one_build(parts, p):
    done = steps_ = 0
    while done < parts:
        done = 0 if r31.random() < p else done + 1
        steps_ += 1
    return steps_


tried = np.mean([one_build(100, .01) for _ in range(6000)])
ratio = work(1000, .01) / (111 * work(10, .01))
report("31 A thing of 1,000 parts, with one chance in 100 of falling apart at each step, takes about 2,000 times less work if every ten parts hold on their own",
       abs(tried / work(100, .01) - 1) < .05 and 1900 < ratio < 2050, f"ratio {ratio:,.0f}; formula tried on 100 parts: {tried:.0f} against {work(100, .01):.0f}")

# ---------------------------------------------------------------- 32, 33. does nature itself need awakened people?
WHOLE = {**CORE, **SIGNS, **STUDY, **EXPLORE}
FIRST_PEOPLE = {"coming of people": ({"B": 1, "A": 1}, {"A": 1, "L": 1})}    # nature in its own course brings forth human beings
OWN_LOSS = {"a loss of nature's own": ({"B": 1}, {"W": 1})}                   # something leaves the round without people


def lasting_with_first_three(rx):
    rest = [s for s in KINDS if s not in "MBA"]
    sets_ = (("M", "B", "A") + extra for k in range(len(rest) + 1) for extra in itertools.combinations(rest, k))
    return ["".join(S) for S in sets_ if keeps_going(rx, S)]


alone, with_coming, with_loss = (lasting_with_first_three({**WHOLE, **x}) for x in ({}, FIRST_PEOPLE, OWN_LOSS))
report("32 The first three orders keep themselves up without people, as long as nature brings forth none",
       "MBA" in alone, f"{alone}")
report("32b Let nature bring forth people in its own course, and every lasting whole that holds the first three orders holds knowers",
       len(with_coming) > 0 and all("K" in S for S in with_coming), f"{with_coming}")
report("32c The same follows if the first three orders have any loss of their own that only knowers make good",
       len(with_loss) > 0 and all("K" in S for S in with_loss), f"{with_loss}")

left_over = 0.0
for _ in range(200):                                                        # three rounds of two places each, then a last place
    P = np.zeros((7, 7))
    for r in range(3):
        a, b = 2 * r, 2 * r + 1
        out = rng.uniform(.005, .05)
        there, back = rng.uniform(.1, .9), rng.uniform(.1, .9) * (1 - out)
        P[a, b], P[a, a] = there, 1 - there
        P[b, a], P[b, min(b + 1, 6)] = back, out
        P[b, b] = 1 - back - out
    P[6, 6] = 1
    left_over = max(left_over, 1 - np.linalg.matrix_power(P, 200000)[0, 6])
report("33 Where a one-way step out of a round stays open, a unit leaves that round sooner or later; only a place with no way out keeps it",
       left_over < 1e-9, "200 random chains of three rounds and a last place")

# ---------------------------------------------------------------- 34. order at every level
def rays(A):
    """Directions from which every non-negative way of working that diminishes nothing in A can be put together."""
    n = A.shape[1]
    rows, out = np.vstack([np.eye(n), A]), {}
    for pick in itertools.combinations(range(len(rows)), n - 1):
        _, s, vt = np.linalg.svd(rows[list(pick)])
        if (s > 1e-9).sum() == n - 1:
            for v in (vt[-1], -vt[-1]):
                if (rows @ v > -1e-9).all():
                    v = np.round(v / np.abs(v).max(), 9) + 0.0
                    out[tuple(v)] = v
    return np.array(list(out.values())).reshape(-1, n).T


def goes_on(G, A):
    """Can the ways of working in G be combined so that every change goes on and nothing in A is diminished?"""
    if not G.shape[1]:
        return False
    return linprog(np.zeros(G.shape[1]), A_ub=-np.vstack([A @ G, G]), b_ub=np.r_[np.zeros(len(A)), -np.ones(len(G))],
                   method="highs").status == 0


CH, small, large = 3, 4, 2                                                  # changes in a small unit; small units; larger units of two
tally = dict(same=0, going=0, parts_only=0, part_fails=0)
TRIALS34 = 1200
for _ in range(TRIALS34):
    n = CH * small
    own, inner, common = np.zeros((small, n)), np.zeros((large, 2, n)), rng.integers(-2, 3, (2, n)).astype(float)
    for u in range(small):
        own[u, CH * u:CH * (u + 1)] = rng.integers(-2, 3, CH)               # a kind that only this small unit alters
        inner[u // 2][:, CH * u:CH * (u + 1)] = rng.integers(-2, 3, (2, CH))  # kinds shared only inside one larger unit
    direct = goes_on(np.eye(n), np.vstack([own, *inner, common]))            # the whole looked at in one go
    ways, each_in_order = [], True
    for U in range(large):                                                  # the same, level by level
        block = slice(2 * CH * U, 2 * CH * (U + 1))
        G = np.hstack([np.eye(n)[:, CH * u:CH * (u + 1)] @ rays(own[u:u + 1, CH * u:CH * (u + 1)]) for u in (2 * U, 2 * U + 1)])
        G = G @ rays(inner[U] @ G) if G.shape[1] > 1 else G[:, :0]
        ways.append(G)
        each_in_order &= G.shape[1] > 0 and (G.sum(1)[block] > 1e-9).all()
    by_level = each_in_order and goes_on(np.hstack(ways), common)
    tally["same"] += direct == by_level
    tally["going"] += direct
    tally["parts_only"] += each_in_order and not direct
    tally["part_fails"] += direct and not each_in_order
report("34 Units within larger units within a whole: the whole keeps itself up exactly when each unit is an order in itself and what they share is kept up, level by level",
       tally["same"] == TRIALS34 and tally["going"] > 50 and tally["part_fails"] == 0,
       f"{TRIALS34} random wholes: {tally['going']} keep themselves up; none does so with a part in disorder")
report("34b Order in every part is not enough by itself: the parts must also give one another what they take",
       tally["parts_only"] > 0, f"{tally['parts_only']} wholes fail although every part is an order in itself")

# ---------------------------------------------------------------- 35. courses: runs of changes, end to end and side by side
rng = np.random.default_rng(20261227)


def run(x, course):
    """Where a run of changes leads from x, or None if one of them is not possible when its turn comes."""
    x = np.array(x)
    for a, b in course:
        if (x < a).any():
            return None
        x = x - a + b
    return x


def walk(x, changes, steps):
    course = []
    for _ in range(steps):
        can = [r for r in changes if (x >= r[0]).all()]
        if not can:
            break
        r = can[rng.integers(len(can))]
        course.append(r)
        x = x - r[0] + r[1]
    return course, x


ok35, TRIALS35 = 0, 400
for _ in range(TRIALS35):
    changes = []
    for _ in range(5):                                                      # each change keeps the number of units
        n = rng.integers(1, 4)
        changes.append(tuple(np.bincount(rng.integers(0, 4, n), minlength=4) for _ in range(2)))
    x = np.bincount(rng.integers(0, 4, 7), minlength=4)
    first, y = walk(x, changes, 6)
    second, z = walk(y, changes, 6)
    beside = rng.integers(0, 3, 4)
    ok35 += ((run(x, []) == x).all() and (run(x, first + second) == z).all() and x.sum() == y.sum() == z.sum()
             and (run(x + beside, first + second) == z + beside).all())
report("35 Courses join end to end, go on just as well beside other things, and keep what each of their changes keeps",
       ok35 == TRIALS35, f"{TRIALS35} random lists of five changes")


# ---------------------------------------------------------------- 36. three units joined in any order
def joined(ways, shared):
    """Ways of working of a joined unit: those of its members, held to what only they share."""
    G = np.hstack(ways)
    if G.shape[1] == 0 or len(shared) == 0:
        return G
    if G.shape[1] == 1:
        return G if (shared @ G > -1e-9).all() else G[:, :0]
    return G @ rays(shared @ G)


agree36 = going36 = 0
TRIALS36, E9 = 500, np.eye(9)
for _ in range(TRIALS36):
    def kind(units):
        row = np.zeros(9)
        for u in units:
            row[3 * u:3 * u + 3] = rng.integers(-2, 3, 3)
        return row
    own = [kind([u]) for u in range(3)]
    two = {frozenset(pair): kind(pair)[None, :] for pair in ((0, 1), (1, 2), (0, 2))}
    all_three = kind((0, 1, 2))[None, :]
    ways = [E9[:, 3 * u:3 * u + 3] @ rays((own[u] @ E9[:, 3 * u:3 * u + 3])[None, :]) for u in range(3)]
    direct = goes_on(E9, np.vstack([*own, *two.values(), all_three]))
    in_order = []
    for pair in ((0, 1), (1, 2), (0, 2)):
        third = ({0, 1, 2} - set(pair)).pop()
        G = joined([ways[u] for u in pair], two[frozenset(pair)])
        rest = np.vstack([v for k, v in two.items() if k != frozenset(pair)] + [all_three])
        in_order.append(goes_on(np.hstack([G, ways[third]]), rest))
    agree36 += all(r == direct for r in in_order)
    going36 += direct
report("36 Three units may be joined in any order: the test of the whole comes out the same", agree36 == TRIALS36 and going36 > 50,
       f"{TRIALS36} random wholes of three units, {going36} of which keep themselves up")


# ---------------------------------------------------------------- 37. what can be reached does not simply add up
def reached(changes, start):
    seen, todo = {start}, [start]
    while todo:
        x = todo.pop()
        for a, b in changes:
            if x.count(a):
                y = "".join(sorted(x.replace(a, "", 1) + b))
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
    return seen


part1, part2 = [("a", "s"), ("t", "b")], [("s", "t")]
one_then_two = set().union(*(reached(part2, x) for x in reached(part1, "a")))
two_then_one = set().union(*(reached(part1, x) for x in reached(part2, "a")))
report("37 Two parts between which things pass to and fro reach what neither reaches, and what they do not reach one after the other",
       "b" in reached(part1 + part2, "a") and "b" not in one_then_two | two_then_one)


# ---------------------------------------------------------------- 38. lasting statements
def leading_to(n):
    """Every way in which n conditions can lead to one another."""
    pts, off = range(n), [(i, j) for i in range(n) for j in range(n) if i != j]
    for bits in itertools.product((0, 1), repeat=len(off)):
        L = {(i, i) for i in pts} | {p for p, b in zip(off, bits) if b}
        if all((i, l) in L for i, j in L for k, l in L if j == k):
            yield L


def lasting(n, L):
    return [frozenset(U) for r in range(n + 1) for U in itertools.combinations(range(n), r)
            if all(q in U for p in U for q in range(n) if (p, q) in L)]


def never(n, L, U):
    return frozenset(p for p in range(n) if not any((p, q) in L and q in U for q in range(n)))


levels = {(i, j) for i in range(5) for j in range(i, 5)}
answers = lasting(5, levels)
report("38 On five levels a lasting statement has six possible answers: true from one of the five onwards, or never",
       len(answers) == 6 and all(not U or U == frozenset(range(min(U), 5)) for U in answers)
       and [len(never(5, levels, U)) for U in sorted(answers, key=len)] == [5, 0, 0, 0, 0, 0])
n38 = planes = middle = open_way = 0
for n in (1, 2, 3, 4):
    for L in leading_to(n):
        n38 += 1
        U_all = lasting(n, L)
        planes += all(all((p in U) == (q in U) for U in U_all) == ((p, q) in L and (q, p) in L) for p in range(n) for q in range(n))
        middle += all(U | never(n, L, U) == frozenset(range(n)) for U in U_all) == all((q, p) in L for p, q in L)
        open_way += all((p in never(n, L, never(n, L, U))) == all(any((q, r) in L and r in U for r in range(n)) for q in range(n) if (p, q) in L)
                        for U in U_all for p in range(n))
report("38b Two conditions share a plane <=> the same lasting statements hold in both; yes-or-no logic will do <=> every step has a way back",
       planes == middle == open_way == n38, f"all {n38} ways in which up to four conditions can lead to one another")

# ---------------------------------------------------------------- 39. views that agree pair by pair
fits = [R for R in itertools.product((0, 1), repeat=4) if (R[0] or R[1]) and (R[2] or R[3]) and (R[0] or R[2]) and (R[1] or R[3])]
good39 = n39 = 0
for n in (2, 3, 4):
    pairs = list(itertools.combinations(range(n), 2))
    states = list(itertools.product((0, 1), repeat=n))
    fit = {(i, j): np.array([[R[2 * s[i] + s[j]] for s in states] for R in fits], bool) for i, j in pairs}
    for k in range(len(pairs) + 1):
        for links in itertools.combinations(pairs, k):
            left = np.ones((1, len(states)), bool)
            for e in links:                                                 # every choice of what fits, link by link
                left = np.unique((left[:, None, :] & fit[e][None, :, :]).reshape(-1, len(states)), axis=0)
            G = nx.Graph()
            G.add_nodes_from(range(n))
            G.add_edges_from(links)
            good39 += left.any(1).all() == nx.is_forest(G)
            n39 += 1
report("39 Views that agree on every link always come from one view of the whole <=> the links have no loop",
       good39 == n39, f"all {n39} patterns of links among 2, 3 and 4 members with two states each")

# ---------------------------------------------------------------- 40. the four parts of the joined list
KINDS = {"F": "soil", "P": "plants", "W": "matter to take up", "A": "animals", "J": "free jeevan", "C": "children", "H": "rested people",
         "T": "tired people", "S": "goods made", "G": "goods at hand", "w": "used goods", "R": "sound relations", "r": "broken relations"}


def seventeen(y):
    """The joined list of the whole, where a day's work makes y days' upkeep."""
    return {"growth": (1, "P F", "P P"), "withering": (1, "P", "W"), "rotting": (1, "W", "F"),
            "making": (2, "H " + "P " * y, "T " + "S " * y), "exchange": (2, "H S R", "H G R"),
            "health": (2, "T G", "H w"), "giving back": (2, "H " + "w " * y, "T " + "F " * y),
            "animals live": (3, "A P", "A W"), "animals breed": (3, "A P P J", "A A"), "animals die": (3, "A", "W W J"),
            "birth": (3, "H G J", "H C"), "death": (3, "T", "W W J"),
            "justice": (4, "H r", "H R"), "education": (4, "H C G", "H H"), "tiring": (4, "H", "T"),
            "children live": (4, "C G", "C w"), "falling out": (4, "R", "r")}


def net(change):
    return np.array([change[2].split().count(k) - change[1].split().count(k) for k in KINDS])


def going(names, y):
    M = np.array([net(seventeen(y)[c]) for c in names]).T
    r = linprog(np.ones(len(names)), A_ub=-M, b_ub=np.zeros(len(KINDS)), bounds=[(1, None)] * len(names), method="highs")
    return dict(zip(names, r.x)) if r.status == 0 else None


alone = {}
for y in (1, 2, 3, 4, 5):
    alone[y] = [P for k in range(1, 5) for P in itertools.combinations((1, 2, 3, 4), k)
                if going([c for c, v in seventeen(y).items() if v[0] in P], y)]
animals = [c for c, v in seventeen(4).items() if v[0] == 1 or c.startswith("animals")]
report("40 Of the four parts only nature goes on by itself; all four together do when a day's work makes more than two days' upkeep",
       all(alone[y] == [(1,), (1, 2)][:1 + (y > 1)] for y in (1, 2)) and all(alone[y] == [(1,), (1, 2, 3, 4)] for y in (3, 4, 5))
       and going(animals, 4) is not None, "; ".join(f"yield {y}: {alone[y]}" for y in alone))
rates = going(list(seventeen(4)), 4)
table = {part: sum(rates[c] * net(v) for c, v in seventeen(4).items() if v[0] == part) for part in (1, 2, 3, 4)}
shown = {part: {KINDS[k]: round(float(v), 6) for k, v in zip(KINDS, row) if abs(v) > 1e-9} for part, row in table.items()}
report("40b What the four parts pass to one another at one such pace adds up to nothing, kind by kind",
       np.abs(sum(table.values())).max() < 1e-9 and shown == {
           1: {"soil": -4, "plants": 9, "matter to take up": -5},
           2: {"soil": 4, "plants": -6, "goods at hand": 3.5, "used goods": -1.5},
           3: {"plants": -3, "matter to take up": 5, "children": 1, "tired people": -1, "goods at hand": -1},
           4: {"children": -1, "tired people": 1, "goods at hand": -2.5, "used goods": 1.5}}, str(shown))

# ---------------------------------------------------------------- 41. the garden, a first list to read
SOIL, SEED, PLANT, DEAD, WHOLE = range(5)                      # WHOLE is the complete atom
SIZE = np.array([1, 1, 3, 1, 1])
GARDEN = {"growing": ((2, 1, 0, 0, 0), (0, 0, 1, 0, 0)), "seeding": ((0, 0, 1, 0, 0), (0, 2, 0, 1, 0)),
          "dying": ((0, 1, 0, 0, 0), (0, 0, 0, 1, 0)), "rotting": ((0, 0, 0, 1, 0), (1, 0, 0, 0, 0)),
          "completion": ((1, 0, 0, 0, 0), (0, 0, 0, 0, 1))}
FOUR = ["growing", "seeding", "dying", "rotting"]


def step(x, name):
    a, b = GARDEN[name]
    return tuple(p - q + r for p, q, r in zip(x, a, b)) if all(p >= q for p, q in zip(x, a)) else None


def garden_reach(x, names):
    seen, todo = {x}, [x]
    while todo:
        y = todo.pop()
        for c in names:
            z = step(y, c)
            if z is not None and z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


x = start = (2, 1, 0, 0, 0)
for c in ["growing", "seeding", "dying", "rotting", "rotting"]:
    x = step(x, c)
report("41 The garden: every line balances, and one growing, one seeding, one death and two rottings close a round",
       all(SIZE @ np.array(a) == SIZE @ np.array(b) for a, b in GARDEN.values()) and x == start, f"back at {x}")


def most_growing(x, names, memo):
    """largest number of growings on any course; the courses are finite here, because nothing rots"""
    if x not in memo:
        memo[x] = max([0] + [most_growing(step(x, c), names, memo) + (c == "growing") for c in names if step(x, c)])
    return memo[x]


bound = [most_growing((n, 1, 0, 0, 0), ["growing", "seeding", "dying"], {}) for n in range(0, 11, 2)]
report("41b Without rotting, ten measures of soil give five plants and no more", bound == [0, 1, 2, 3, 4, 5], f"most plants from 0, 2, ..., 10 measures: {bound}")

places = [x for n in range(1, 10) for x in itertools.product(range(n + 1), repeat=5) if SIZE @ np.array(x) == n]
after = {x: garden_reach(x, list(GARDEN)) for x in places}
report("41c No course undoes a completion, and none brings a seed or a plant back once both are gone",
       all(y[WHOLE] >= x[WHOLE] for x in places for y in after[x])
       and all(y[SEED] == y[PLANT] == 0 for x in places if x[SEED] == x[PLANT] == 0 for y in after[x]),
       f"{len(places)} situations with up to 9 measures")

M = np.array([np.subtract(b, a) for a, b in GARDEN.values()]).T
keep = sp.Matrix(M[:, :4]).nullspace()
five = linprog(np.ones(5), A_ub=-M, b_ub=np.zeros(5), bounds=[(1, None)] * 5, method="highs")
report("41d Lines 1 to 4 can go on for ever at rates 1 : 1 : 1 : 2 and no others; with line 5 no rates will do",
       len(keep) == 1 and list(keep[0] / keep[0][0]) == [1, 1, 1, 2] and five.status == 2, str(list(keep[0] / keep[0][0])))


def lasting(names):
    """statements about one measure of matter that go on holding once they hold"""
    kinds = [SOIL, SEED, PLANT, DEAD] + ([WHOLE] if "completion" in names else [])
    leads = {(i, j) for c in names for i in kinds for j in kinds if GARDEN[c][0][i] and GARDEN[c][1][j]}
    return [set(U) for k in range(len(kinds) + 1) for U in itertools.combinations(kinds, k)
            if all(j in U for i, j in leads if i in U)]


with5, without5 = lasting(list(GARDEN)), lasting(FOUR)
report("41e Of one measure of matter three lasting things can be said, and two if line 5 is struck out",
       with5 == [set(), {WHOLE}, {SOIL, SEED, PLANT, DEAD, WHOLE}] and len(without5) == 2, f"{len(with5)} and {len(without5)}")

print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
sys.exit(0 if all(RESULTS) else 1)
