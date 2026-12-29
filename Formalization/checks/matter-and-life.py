"""Checks on matter and life, for the book "A Formalization of Madhyasth Darshan" (Appendix C.2).

Run:  python matter-and-life.py      (about ten seconds)
Needs numpy, scipy, networkx, sympy.

The worked example uses real substances as stand-ins. Glucose stands for the nourishment-element,
glycine for the composition-element, and a cell is one unit of each. The choice is the book's own.
"""
import itertools
import random
import sys
from collections import Counter

import networkx as nx
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import linprog
from sympy.matrices.normalforms import smith_normal_form

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261225)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(("PASS  " if ok else "FAIL  ") + name + (("  |  " + detail) if detail else ""))


# ---------------------------------------------------------------- the worked example
ATOM = dict(H=(1, 1), C=(12, 6), N=(14, 7), O=(16, 8))  # particles at the centre, particles in the orbits
MAKE = {  # atoms in one unit
    "H": dict(H=1), "C": dict(C=1), "N": dict(N=1), "O": dict(O=1),
    "H2": dict(H=2), "O2": dict(O=2), "N2": dict(N=2), "CO2": dict(C=1, O=2),
    "water": dict(H=2, O=1), "acid": dict(H=2, C=1, O=3), "alkali": dict(N=1, H=3),
    "nourish": dict(C=6, H=12, O=6), "compose": dict(C=2, H=5, N=1, O=2),
}
CELL = {a: MAKE["nourish"].get(a, 0) + MAKE["compose"].get(a, 0) for a in ATOM}
for k in ("cell0", "seed1", "seed2", "residue"):
    MAKE[k] = dict(CELL)
for k in ("plant1", "plant2"):
    MAKE[k] = {a: 3 * n for a, n in CELL.items()}

LINES = {0: {"cell0"}, 1: {"seed1", "plant1"}, 2: {"seed2", "plant2"}}  # the carriers of each method
LIVING = set().union(*LINES.values())
COMPOSED = ("H2", "O2", "N2", "CO2", "water", "acid", "alkali", "nourish", "compose")


def there_and_back(d):
    return {**d, **{n + ", back": (b, a) for n, (a, b) in d.items()}}


JOIN = {k + " joined": (dict(MAKE[k]), {k: 1}) for k in COMPOSED}                              # change 7
PART = {k + " comes apart": ({k: 1}, dict(MAKE[k])) for k in (*COMPOSED, "residue")}           # change 8
COMPOUND = there_and_back({                                                                    # changes 9, 10
    "water made": (dict(H2=2, O2=1), dict(water=2)),
    "carbon burnt": (dict(C=1, O2=1), dict(CO2=1)),
    "acid made": (dict(CO2=1, water=1), dict(acid=1)),
    "alkali made": (dict(N2=1, H2=3), dict(alkali=2)),
})
FOOD = there_and_back({                                                                        # change 11
    "nourish made in water": (dict(acid=6), dict(nourish=1, O2=6)),
    "compose made in water": (dict(acid=4, alkali=2), dict(compose=2, water=2, O2=3)),
})
ELEVATION = {"elevation": (dict(nourish=1, compose=1), dict(cell0=1))}                         # change 12
GROWTH = {                                                                                     # changes 13 to 15
    "cell0 multiplies": (dict(cell0=1, nourish=1, compose=1), dict(cell0=2)),
    "seed1 grows": (dict(seed1=1, nourish=2, compose=2), dict(plant1=1)),
    "plant1 seeds": (dict(plant1=1), dict(seed1=2, residue=1)),
    "seed2 grows": (dict(seed2=1, nourish=2, compose=2), dict(plant2=1)),
    "plant2 seeds": (dict(plant2=1), dict(seed2=2, residue=1)),
}
METHOD = {"method 0 to 1": (dict(cell0=1), dict(seed1=1)),                                     # change 16
          "method 1 to 2": (dict(seed1=1), dict(seed2=1))}
AIRS = {}                                                                                      # changes 17, 18
for k in ("cell0", "plant1", "plant2"):
    AIRS[k + " makes nourishment"] = ({k: 1, "CO2": 6, "water": 6}, {k: 1, "nourish": 1, "O2": 6})
    AIRS[k + " makes composition"] = ({k: 1, "CO2": 4, "water": 2, "alkali": 2}, {k: 1, "compose": 2, "O2": 3})
    AIRS[k + " breathes"] = ({k: 1, "nourish": 1, "O2": 6}, {k: 1, "CO2": 6, "water": 6})
DECOMPOSE = {k + " decomposes": ({k: 1}, dict(residue=3 if k.startswith("plant") else 1))      # change 19
             for k in sorted(LIVING)}
ROT = {"residue rots": (dict(residue=2, O2=15), dict(CO2=16, alkali=2, water=14))}             # change 20
BURY = {"residue buried": (dict(residue=2), dict(C=15, CO2=1, water=14, alkali=2))}            # change 21

RETURN = {**DECOMPOSE, **ROT, **BURY}
CORE = {**COMPOUND, **FOOD, **ELEVATION, **GROWTH, **METHOD, **AIRS, **RETURN}  # molecules and life
UPPER = {**CORE, **JOIN, **PART}                                                # the same with joining from atoms


def without(rx, *parts):
    drop = set().union(*parts)
    return {n: r for n, r in rx.items() if n not in drop}


def atomic(cmax=16, pmax=8):
    """Changes 1 to 6 for all atoms with at most cmax particles at the centre and pmax in the orbits."""
    ok = lambda c, p: 1 <= p <= c <= cmax and p <= pmax
    rx = {"meeting": ({"e": 2}, {(1, 1): 1}), "smallest atom breaks": ({(1, 1, "*"): 1}, {"e": 2})}
    for c in range(1, cmax + 1):
        for p in range(1, min(c, pmax) + 1):
            rx[f"{c},{p} excited"] = ({(c, p): 1}, {(c, p, "*"): 1})
            rx[f"{c},{p} calmed"] = ({(c, p, "*"): 1}, {(c, p): 1})
            for d in ((c + 1, p), (c, p + 1)):
                if ok(*d):
                    rx[f"{c},{p} absorbs to {d}"] = ({(c, p): 1, "e": 1}, {d: 1})
            for d in ((c - 1, p), (c, p - 1)):
                if ok(*d):
                    rx[f"{c},{p} gives to {d}"] = ({(c, p, "*"): 1}, {d: 1, "e": 1})
    return rx


def whole_list():
    as_pair = lambda d: {ATOM.get(k, k): n for k, n in d.items()}
    return {**atomic(), **{n: (as_pair(a), as_pair(b)) for n, (a, b) in UPPER.items()}}


WHOLE = whole_list()


def particles(k):
    if k == "e":
        return 1
    if isinstance(k, tuple):
        return k[0] + k[1]
    return sum(n * sum(ATOM[a]) for a, n in MAKE[k].items())


def kinds_of(rx):
    return sorted({k for a, b in rx.values() for k in (*a, *b)}, key=str)


def matrix(rx):
    ks = kinds_of(rx)
    ix = {k: i for i, k in enumerate(ks)}
    M = np.zeros((len(ks), len(rx)))
    for j, (a, b) in enumerate(rx.values()):
        for k, n in a.items():
            M[ix[k], j] -= n
        for k, n in b.items():
            M[ix[k], j] += n
    return ks, M


# ---------------------------------------------------------------- 1. what is kept
balanced = lambda rx, count: all(sum(n * count(k) for k, n in a.items()) == sum(n * count(k) for k, n in b.items())
                                 for a, b in rx.values())
report("1  Every change keeps the number of particles", balanced(WHOLE, particles),
       f"{len(kinds_of(WHOLE))} kinds, {len(WHOLE)} changes")
report("1b From the molecules upwards every change keeps the number of atoms of each sort",
       all(balanced(UPPER, lambda k, at=at: MAKE[k].get(at, 0)) for at in ATOM), f"{len(UPPER)} changes, 4 sorts of atom")
kept = lambda rx: len(kinds_of(rx)) - np.linalg.matrix_rank(matrix(rx)[1])
report("1c Nothing else is kept: one count for the whole list, four from the molecules upwards",
       kept(WHOLE) == 1 and kept(UPPER) == 4 and kept(CORE) == 4, "found from the rank of the table of changes")

# ---------------------------------------------------------------- 2. what a group sees
D = sp.Matrix(matrix(UPPER)[1].astype(int).tolist())
inv = [abs(x) for x in smith_normal_form(D, domain=sp.ZZ).diagonal() if x != 0]
report("2  Situations taken as equal when changes and their undoings join them: one whole number for each sort of atom",
       len(kinds_of(UPPER)) - len(inv) == 4 and set(inv) == {1}, "free group on 4 generators, no leftover finite part")
D = sp.Matrix(matrix({**atomic(5, 4)})[1].astype(int).tolist())
inv = [abs(x) for x in smith_normal_form(D, domain=sp.ZZ).diagonal() if x != 0]
report("2b The same for lone particles and atoms: a single whole number",
       len(kinds_of(atomic(5, 4))) - len(inv) == 1 and set(inv) == {1}, "atoms of up to 5 + 4 particles")

# ---------------------------------------------------------------- 3. definite proportion
EXTRA = {**MAKE, "O3": dict(O=3), "CO": dict(C=1, O=1)}


def ways(parts, whole):
    els = sorted({a for m in (*parts, whole) for a in EXTRA[m]})
    return sp.Matrix([[EXTRA[m].get(a, 0) for m in parts] + [-EXTRA[whole].get(a, 0)] for a in els]).nullspace()


one = ways(["H2", "O2"], "water")
found = [(a, b, c) for a in range(25) for b in range(25) for c in range(1, 25) if 2 * a == 2 * c and 2 * b == c]
report("3  Hydrogen and oxygen make water in one proportion only", len(one) == 1 and all(
    v == (2 * v[1], v[1], 2 * v[1]) for v in found), f"all {len(found)} whole-number ways up to 24 are multiples of 2, 1, 2")
report("3b With a second form of oxygen the proportion is no longer fixed", len(ways(["H2", "O2", "O3"], "water")) == 2
       and len(ways(["CO", "O2", "C"], "CO2")) == 2, "two independent ways, as also for carbon dioxide from three parts")
ok = True
for _ in range(400):
    n = random.randint(2, 4)
    parts = [[random.randint(0, 4) for _ in range(5)] for _ in range(n)]
    if sp.Matrix(parts).rank() < n:
        continue
    want = [random.randint(1, 5) for _ in range(n)]
    whole = [sum(w * p[i] for w, p in zip(want, parts)) for i in range(5)]
    ok &= len(sp.Matrix([[p[i] for p in parts] + [-whole[i]] for i in range(5)]).nullspace()) == 1
report("3c Independent parts always give one proportion", ok, "400 random sets of parts, dependent ones left out")

# ---------------------------------------------------------------- 4. mixture and compound
open_in = lambda x, rx: {n for n, (a, b) in rx.items() if all(x.get(k, 0) >= v for k, v in a.items())}
ok = lost = 0
for _ in range(3000):
    x, y = ({k: random.choice((0, 0, 0, 1, 2, 6)) for k in kinds_of(CORE)} for _ in range(2))
    ok += open_in(x, CORE) | open_in(y, CORE) <= open_in({k: x[k] + y[k] for k in x}, CORE)
report("4  In a mixture nothing that a part could do is lost", ok == 3000, "3,000 random pairs of situations")
before, after = open_in(dict(H2=2, O2=1), UPPER), open_in(dict(water=2), UPPER)
report("4b In a compound the parts can no longer do what they could, and something else is open",
       not before & after and before and after, f"before: {sorted(before)}; after: {sorted(after)}")


# ---------------------------------------------------------------- 5. planes
def leads(rx):
    G = nx.DiGraph()
    for a, b in rx.values():
        G.add_nodes_from([*a, *b])
        G.add_edges_from((u, v) for u in a if a[u] > b.get(u, 0) for v in b if b[v] > a.get(v, 0))
    return G


planes = lambda rx: sorted((sorted(map(str, c)) for c in nx.strongly_connected_components(leads(rx))), key=len, reverse=True)
report("5  With the return, both orders are one plane", len(planes(WHOLE)) == 1 and len(planes(CORE)) == 1,
       f"{len(kinds_of(WHOLE))} kinds from the lone particle up, {len(kinds_of(CORE))} from the molecule up")
p = planes(without(CORE, RETURN))
report("5b Without the return they fall into five", len(p) == 5 and len(p[0]) == 10,
       f"matter ({len(p[0])} kinds) and " + "; ".join(", ".join(c) for c in p[1:]))
report("5c Decomposition into residue is not enough, the residue has to be taken up again",
       len(planes(without(CORE, ROT, BURY))) == 5 and len(planes(without(CORE, ROT))) == len(planes(without(CORE, BURY))) == 1,
       "rotting alone or burial alone closes the cycle")


def every_change_in_a_round(rx):
    M = matrix(rx)[1]
    return linprog(np.zeros(M.shape[1]), A_eq=M, b_eq=np.zeros(M.shape[0]), bounds=[(1, None)] * M.shape[1],
                   method="highs").status == 0


report("5d With the return some round uses every change, without it none does",
       every_change_in_a_round(WHOLE) and every_change_in_a_round(CORE) and not every_change_in_a_round(without(CORE, RETURN)))

# ---------------------------------------------------------------- 6. one full turn, step by step
start = dict(seed1=1, nourish=2, compose=2, CO2=16, water=14, alkali=2)
turn = ["seed1 grows", "plant1 makes nourishment", "plant1 makes nourishment", "plant1 makes composition",
        "plant1 seeds", "seed1 decomposes", "residue rots"]
now, ran = Counter(start), True
for step in turn:
    a, b = CORE[step]
    ran &= all(now[k] >= n for k, n in a.items())
    now.subtract(a)
    now.update(b)
report("6  Seed to plant to seed: seven changes in order, and everything is as it was", ran and +now == Counter(start),
       "starting from one seed with its food, 16 carbon dioxide, 14 water and 2 alkali")
short = {"acid made": 16, "nourish made in water": 2, "compose made in water": 1, "cell0 multiplies": 2,
         "cell0 decomposes": 2, "residue rots": 1}
net = Counter()
for n, w in short.items():
    for k, v in CORE[n][0].items():
        net[k] -= w * v
    for k, v in CORE[n][1].items():
        net[k] += w * v
report("6b The round by way of water, acid and alkali also closes", not any(net.values()), f"{sum(short.values())} changes")


# ---------------------------------------------------------------- 7. a round, or a quantity that every change lowers
def alternatives(M):
    n, r = M.shape
    a = linprog(np.zeros(r), A_eq=np.vstack([M, np.ones(r)]), b_eq=np.r_[np.zeros(n), 1], bounds=[(0, None)] * r,
                method="highs").status == 0
    b = linprog(np.zeros(n), A_ub=M.T, b_ub=-np.ones(r), bounds=[(None, None)] * n, method="highs").status == 0
    return a, b


seen = Counter()
for _ in range(1500):
    n, r = random.randint(2, 6), random.randint(1, 7)
    seen[alternatives(np.array([[random.choice((-2, -1, 0, 0, 1, 2)) for _ in range(r)] for _ in range(n)], float))] += 1
report("7  Either there is a round or some quantity falls in every change, never both and never neither",
       set(seen) == {(True, False), (False, True)}, f"1,500 random lists: {seen[(True, False)]} with a round, {seen[(False, True)]} without")
turning = {n: CORE[n] for n in set(turn)}
drive = {n for n in turning if alternatives(matrix(without(turning, {n}))[1]) == (False, True)}
report("7b In the turn of check 6 no quantity falls in every change, and leaving out any one change makes such a quantity possible",
       alternatives(matrix(turning)[1]) == (True, False) and drive == set(turning), f"{len(turning)} different changes")


# ---------------------------------------------------------------- 8. matter: every arrangement from every other
def small_world(n, living=False):
    atoms = [(c, p) for c in range(1, n) for p in range(1, c + 1) if c + p <= n]
    size = {"e": 1, **{a: sum(a) for a in atoms}, **{(*a, "*"): sum(a) for a in atoms}}
    rx = [({"e": 2}, {(1, 1): 1}), ({(1, 1, "*"): 1}, {"e": 2})]
    for c, p in atoms:
        rx += [({(c, p): 1}, {(c, p, "*"): 1}), ({(c, p, "*"): 1}, {(c, p): 1})]
        rx += [({(c, p): 1, "e": 1}, {d: 1}) for d in ((c + 1, p), (c, p + 1)) if d in size]
        rx += [({(c, p, "*"): 1}, {d: 1, "e": 1}) for d in ((c - 1, p), (c, p - 1)) if d in size]
    for j in range(2, n // 2 + 1):
        for m in itertools.combinations_with_replacement(atoms, j):
            if sum(map(sum, m)) <= n:
                size[("mol", *m)] = sum(map(sum, m))
                rx += [(dict(Counter(m)), {("mol", *m): 1}), ({("mol", *m): 1}, dict(Counter(m)))]
    if living:  # a carrier with the make-up of two smallest atoms, made only by a carrier
        size["L"] = 4
        rx += [({"L": 1, (1, 1): 2}, {"L": 2}), ({"L": 1}, {(1, 1): 2})]
    ks = sorted(size, key=lambda k: (size[k], str(k)))

    def fill(i, left):
        if left == 0:
            yield ()
        elif i < len(ks):
            for m in range(left // size[ks[i]], -1, -1):
                for rest in fill(i + 1, left - m * size[ks[i]]):
                    yield ((ks[i], m),) + rest if m else rest

    G = nx.DiGraph()
    for s in map(frozenset, fill(0, n)):
        G.add_node(s)
        d = dict(s)
        for a, b in rx:
            if all(d.get(k, 0) >= v for k, v in a.items()):
                t = Counter(d)
                t.subtract(a)
                t.update(b)
                G.add_edge(s, frozenset((k, v) for k, v in t.items() if v))
    return G


counts = []
ok = True
for n in range(2, 10):
    G = small_world(n)
    counts.append(G.number_of_nodes())
    ok &= nx.is_strongly_connected(G)
report("8  Any arrangement of the same particles leads to any other", ok,
       f"all {sum(counts)} arrangements of 2 to 9 particles as lone particles, atoms and molecules")
G = small_world(8, living=True)
alive = {s for s in G if "L" in dict(s)}
report("8b With a living kind that comes only from its own kind, every arrangement can lose it and none can regain it",
       all(nx.descendants(G, s) - alive for s in alive) and not any(nx.descendants(G, s) & alive for s in set(G) - alive),
       f"{len(alive)} of {G.number_of_nodes()} arrangements of 8 particles have it")


# ---------------------------------------------------------------- 9. what can be lost for good
def self_made(rx):
    """All sets of kinds such that every change yielding a member uses a member."""
    ks = kinds_of(rx)
    bit = {k: 1 << i for i, k in enumerate(ks)}
    S = np.arange(1, 1 << len(ks), dtype=np.int64)
    ok = np.ones(S.size, bool)
    for a, b in rx.values():
        ok &= ((S & sum(bit[k] for k in b)) == 0) | ((S & sum(bit[k] for k in a)) != 0)
    S = S[ok]
    keeps = np.zeros(S.size, bool)  # does the set contain every kind in which some sort of atom occurs?
    for at in ATOM:
        m = sum(bit[k] for k in ks if MAKE[k].get(at))
        keeps |= (S & m) == m
    return [frozenset(k for k in ks if s & bit[k]) for s in S.tolist()], keeps.tolist()


def can_be_lost(rx):
    sets, keeps = self_made(rx)
    return [s for s, k in zip(sets, keeps) if not k], len(sets)


shut, n_shut = can_be_lost(without(UPPER, ELEVATION, METHOD))
smallest = {s for s in shut if not any(o < s for o in shut)}
report("9  With elevation and change of method shut, each method can be lost by itself",
       smallest == {frozenset(v) for v in LINES.values()}, f"{len(shut)} of {n_shut} self-made sets can run empty")
with_matter = {k for s in shut for k in s - LIVING}
report("9b The residue is the only material kind that can be lost for good, and only with everything living",
       with_matter == {"residue"} and [s for s in shut if "residue" in s] == [frozenset(LIVING | {"residue"})])
meth, _ = can_be_lost(without(UPPER, ELEVATION))
report("9c With change of method open, a later method can come again while an earlier one lasts",
       {s for s in meth if not any(o < s for o in meth)} == {frozenset(LINES[0])} and
       all(LINES[0] <= s for s in meth), "every set that can run empty contains the first method")
report("9d With elevation and change of method both open nothing can be lost for good", not can_be_lost(UPPER)[0])
later, _ = can_be_lost(without(UPPER, METHOD))
report("9e With elevation open and change of method shut, only the later methods can be lost",
       {s for s in later if not any(o < s for o in later)} == {frozenset(LINES[1]), frozenset(LINES[2])}
       and all(s <= LINES[1] | LINES[2] for s in later))


# ---------------------------------------------------------------- 10. law, regulation and balance
def inside(S, rx):
    return [(a, b) for a, b in rx.values() if set(a) <= S]


def law(S, rx):
    return all(set(b) <= S for a, b in inside(S, rx))


def regulation(S, rx):
    r = inside(S, rx)
    used = {k for a, b in r for k in a if a[k] > b.get(k, 0)}
    return used <= {k for a, b in r for k in b if b[k] > a.get(k, 0)}


def balance(S, rx):
    r = inside(S, rx)
    ks = sorted(S)
    A = np.zeros((len(ks), len(r)))
    for j, (a, b) in enumerate(r):
        for k, n in a.items():
            A[ks.index(k), j] -= n
        for k, n in b.items():
            if k in S:
                A[ks.index(k), j] += n
    return not r or linprog(np.zeros(len(r)), A_ub=-A, b_ub=np.zeros(len(ks)), bounds=[(1, None)] * len(r),
                            method="highs").status == 0


ALL = set(kinds_of(CORE))
MATTER = ALL - LIVING - {"residue"}
no_elev, no_ret = without(CORE, ELEVATION), without(CORE, RETURN)
three = lambda S, rx: (law(S, rx), regulation(S, rx), balance(S, rx))
report("10  Matter alone, elevation shut: law, regulation and balance all hold", three(MATTER, no_elev) == (True,) * 3)
report("10b Matter alone, elevation open: law fails, because the living cell appears", three(MATTER, CORE) == (False, True, False),
       "regulation holds, balance fails too")
report("10c Both orders with the return: all three hold", three(ALL, CORE) == (True,) * 3)
report("10d Both orders without the return: law and regulation hold, balance fails", three(ALL, no_ret) == (True, True, False))


def most_that_can_pile_up(rx):
    """Largest total gain when no kind runs down, each change running at most once per unit of time."""
    M = matrix(rx)[1]
    r = linprog(-M.sum(axis=0), A_ub=-M, b_ub=np.zeros(M.shape[0]), bounds=[(0, 1)] * M.shape[1], method="highs")
    return -r.fun


report("10e Where nothing runs down, nothing piles up either", abs(most_that_can_pile_up(CORE)) < 1e-9
       and abs(most_that_can_pile_up(WHOLE)) < 1e-9, "balance is then a round through every change that goes on")
bound = lambda d: sum(n * particles(k) for k, n in d.items() if k in LIVING | {"residue"})
gain = {n: bound(b) - bound(a) for n, (a, b) in no_ret.items()}
report("10f Without the return the matter held in living units and residue never falls, and every growth raises it",
       min(gain.values()) == 0 and {n for n, v in gain.items() if v > 0} ==
       {"elevation", "cell0 multiplies", "seed1 grows", "seed2 grows"})


def orderly_wholes(rx):
    """Sets in which something happens, nothing outside is made and nothing need run down."""
    ks = kinds_of(rx)
    bit = {k: 1 << i for i, k in enumerate(ks)}
    S = np.arange(1, 1 << len(ks), dtype=np.int64)
    ok, active = np.ones(S.size, bool), np.zeros(S.size, bool)
    for a, b in rx.values():
        am, bm = sum(bit[k] for k in a), sum(bit[k] for k in b)
        can = (S & am) == am
        ok &= ~can | ((S & bm) == bm)
        active |= can
    out = [frozenset(k for k in ks if s & bit[k]) for s in S[ok & active].tolist()]
    return [s for s in out if regulation(s, rx) and balance(s, rx)]


full = orderly_wholes(CORE)
names = sorted(ALL)
sets = (frozenset(k for i, k in enumerate(names) if n >> i & 1) for n in range(1, 1 << len(names)))
in_balance = [s for s in sets if inside(s, CORE) and regulation(s, CORE) and balance(s, CORE)]  # what is only used up runs down
report("10g Balance brings law and regulation with it", set(in_balance) == set(full),
       f"all {2 ** len(ALL) - 1:,} sets of kinds tried; the {len(in_balance)} in balance are the {len(full)} that have all three")
alive = [s for s in full if s & LIVING]
report("10h With every change open, the only orderly whole with anything living in it is the whole of both orders",
       alive == [frozenset(ALL)], f"{len(full)} orderly wholes among {2 ** len(ALL) - 1:,} sets, {len(full) - 1} of matter alone")
part = orderly_wholes(no_elev)
alive = sorted((s for s in part if s & LIVING), key=len)
report("10i With elevation shut there are three, and matter alone is one more",
       len(alive) == 3 and frozenset(MATTER) in part and all(MATTER | {"residue"} <= s for s in alive),
       "all contain every material kind: " + "; ".join(", ".join(sorted(s & LIVING)) for s in alive))
none = [s for s in orderly_wholes(no_ret) if any(set(a) & LIVING for a, b in inside(s, no_ret))]
report("10j Without the return there is none in which a living unit takes part in any change", not none)


# ---------------------------------------------------------------- 11. how long a lineage lasts in a finite stock
def mean_life(stock, ratio, start):
    """Mean time to the last carrier; births ratio*x*(stock-x)/stock, deaths x; unit: one average life."""
    birth = [ratio * x * (stock - x) / stock for x in range(stock + 1)]
    total = 0.0
    for m in range(1, start + 1):
        term, s = 1 / m, 1 / m
        for j in range(m + 1, stock + 1):
            term *= birth[j - 1] / j
            s += term
        total += s
    return total


def mean_life_by_equations(stock, ratio, start):
    A = np.zeros((stock, stock))
    for x in range(1, stock + 1):
        up = ratio * x * (stock - x) / stock
        A[x - 1, x - 1] = -(up + x)
        if x < stock:
            A[x - 1, x] = up
        if x > 1:
            A[x - 1, x - 2] = x
    return np.linalg.solve(A, -np.ones(stock))[start - 1]


table = {n: mean_life(n, 2.0, n // 2) for n in (10, 20, 40, 60, 80)}
report("11  Every lineage in a finite stock ends, but the time grows very fast with the stock",
       all(abs(mean_life_by_equations(n, 2.0, n // 2) / t - 1) < 1e-6 for n, t in table.items()) and
       all(table[b] / table[a] > 5 for a, b in ((10, 20), (20, 40), (40, 60), (60, 80))),
       "average lives until the last carrier: " + ", ".join(f"stock {n}: {t:,.0f}" for n, t in table.items()))


def simulate(stock, ratio, start, runs=2500):
    rng = random.Random(7)
    total = 0.0
    for _ in range(runs):
        x, t = start, 0.0
        while x:
            up = ratio * x * (stock - x) / stock
            t += rng.expovariate(up + x)
            x += 1 if rng.random() * (up + x) < up else -1
        total += t
    return total / runs


sim = simulate(10, 2.0, 5)
report("11b The same found by simulation", abs(sim / table[10] - 1) < 0.08, f"stock 10: {sim:.1f} against {table[10]:.1f}")

# ---------------------------------------------------------------- 12. growth and decay with the simplest rates
run = lambda f, x0, t=400: solve_ivp(f, (0, t), x0, rtol=1e-9, atol=1e-12, method="LSODA").y[:, -1]
ok = True
rows = []
for stock in (2, 5, 10, 20):
    ends = [run(lambda t, x: [x[0] * (1.0 * (stock - x[0]) - 3.0)], [x0])[0] for x0 in (0.01, stock / 2, 0.99 * stock)]
    ok &= all(abs(e - max(0, stock - 3)) < 1e-4 for e in ends)
    rows.append(f"stock {stock}: living {max(0, stock - 3)}, free {min(stock, 3)}")
report("12  Below a threshold life dies out; above it the living share settles from either side", ok, "; ".join(rows))
g, d = (1.0, 1.0), (3.0, 2.9)
end = run(lambda t, x: [x[i] * (g[i] * (10 - x[0] - x[1]) - d[i]) for i in (0, 1)], [3, 0.01], 3000)
report("12b Two methods that live on one food cannot both last", end[0] < 1e-9 and abs(end[1] - 7.1) < 1e-6,
       "the one that manages on less food is left, even from a start of 1 against 300")
NEED = ((2, 1), (1, 2))


def two_foods(t, x):
    free = [max(0.0, 10 - sum(NEED[i][j] * x[i] for i in (0, 1))) for j in (0, 1)]
    return [x[i] * (min(free[j] / NEED[i][j] for j in (0, 1)) - 1) for i in (0, 1)]


ends = [run(two_foods, s, 3000) for s in ([0.01, 3], [3, 0.01], [1, 1])]
report("12c Two methods with unlike needs can both last", all(np.allclose(e, 8 / 3, atol=1e-4) for e in ends),
       "each held back by the food it needs more of; the same end from three starts")

# ---------------------------------------------------------------- 13. fertility: matter released into circulation
def fertility(loss, start):
    """Rock gives up matter where plants grow; a share of what is free is carried off. The whole stock is 100."""
    def f(t, y):
        q, x = y
        free = max(q - x, 0.0)
        return [0.0005 * x * (100 - q) - loss * free, x * (free - 3.0)]
    return solve_ivp(f, (0, 4000), [start, start - 3.0], rtol=1e-7, atol=1e-9, method="BDF", max_step=5).y[0]


q = {k: fertility(*k) for k in ((0.0, 4.0), (0.1, 12.0), (0.1, 8.0), (0.5, 50.0))}
rises = lambda k: (np.diff(q[k]) > -1e-6).all() and q[k][-1] <= 100 + 1e-6
report("13  Plants that release matter from rock raise the matter in circulation, and never past the whole stock",
       rises((0.0, 4.0)) and q[(0.0, 4.0)][-1] > 99, f"from 4 to {q[(0.0, 4.0)][-1]:.0f} of 100 when nothing is carried off")
report("13b When some is carried off there is a point below which plants and fertility run down together",
       rises((0.1, 12.0)) and 90 < q[(0.1, 12.0)][-1] < 95 and q[(0.1, 8.0)][-1] < 1 and q[(0.5, 50.0)][-1] < 1,
       "; ".join(f"{'small' if k[0] < 0.2 else 'large'} loss, from {k[1]:.0f} to {abs(q[k][-1]):.0f}" for k in list(q)[1:]))

# ---------------------------------------------------------------- 14. exchange between atoms
def exchanges(sizes, middle):
    steps = 0
    sizes = list(sizes)
    while True:
        over = [i for i, n in enumerate(sizes) if n > middle]
        under = [i for i, n in enumerate(sizes) if n < middle]
        if not over or not under:
            return steps
        sizes[random.choice(over)] -= 1
        sizes[random.choice(under)] += 1
        steps += 1


ok = True
for _ in range(2000):
    s = [random.randint(2, 30) for _ in range(random.randint(2, 12))]
    m = random.randint(8, 20)
    up, down = sum(max(0, n - m) for n in s), sum(max(0, m - n) for n in s)
    ok &= exchanges(s, m) == min(up, down) <= sum(abs(n - m) for n in s) / 2
report("14  If only overfull atoms gave and only hungry ones took, exchange in a finite stock would stop", ok,
       "2,000 random groups of atoms, whatever the order of exchange")

# ---------------------------------------------------------------- 15. two numbers for an atom
K_ION, ARGON = (40, 19 - 1), (40, 18)
report("15  Charged potassium-40 and neutral argon-40 have the same pair of numbers", K_ION == ARGON,
       "40 at the centre and 18 in the orbits; 19 and 18 protons")
report("15b In the four atoms of the example the centre has at least as many particles as the orbits",
       all(c >= p for c, p in ATOM.values()) and ATOM["H"] == (1, 1), "hydrogen is the smallest atom, one and one")

# ---------------------------------------------------------------- 16. protons, neutrons and electrons
SORT = dict(proton=(1, 1), neutron=(1, 0), electron=(0, -1))  # mass number, charge
count = {k: 2 * mass - charge for k, (mass, charge) in SORT.items()}
nucleus = lambda mass, protons: protons * count["proton"] + (mass - protons) * count["neutron"]
beta = all(nucleus(a, z) == nucleus(a, z + 1) + count["electron"] for a in range(1, 251) for z in range(0, a))
split = all(nucleus(a, z) == nucleus(b, y) + nucleus(a - b, z - y)
            for a, z in ((236, 92), (40, 20), (8, 4)) for b in range(1, a) for y in range(0, z + 1) if 0 <= z - y <= a - b and y <= b)
report("16  Counting a neutron as two particles gives a count that is kept in beta decay, in splitting and in joining",
       beta and split and count == dict(proton=1, neutron=2, electron=1) and min(count.values()) == 1,
       "twice the mass number less the charge")

print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
sys.exit(0 if all(RESULTS) else 1)
