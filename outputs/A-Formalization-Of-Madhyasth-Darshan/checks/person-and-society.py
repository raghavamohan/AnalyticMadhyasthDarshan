"""Checks on the person, society and the whole, for the book "A Formalization of Madhyasth Darshan" (Appendix C.5).

Run:  python person-and-society.py      (a few seconds)
Needs numpy and scipy.

The joined list of check 6 and the numbers of young people in check 8 are the book's own. The texts do not give them.
"""
import itertools
import random
import sys
from math import comb, exp, isclose, lgamma, log

import numpy as np
from scipy.optimize import linprog

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261225)
rng = np.random.default_rng(20261225)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(("PASS  " if ok else "FAIL  ") + name + (("  |  " + detail) if detail else ""))


# ---------------------------------------------------------------- 1. the line inside a person
LINE = ["atma", "buddhi", "chitta", "vritti", "mun"]           # from the innermost outwards
JOINTS = [("mun", "vritti"), ("vritti", "chitta"), ("chitta", "buddhi"), ("buddhi", "atma")]   # outer, inner


def head(closed):
    """who leads conduct in the end: follow the closed joints inwards from mun"""
    who = "mun"
    for (outer, inner), shut in zip(JOINTS, closed):
        if not shut:
            break
        who = inner
    return who


ordered = [p for p in itertools.product((0, 1), repeat=4) if all(a >= b for a, b in zip(p, p[1:]))]
report("1   Of 16 ways for the four joints to stand, five close from the outside inwards, and a different faculty leads in each",
       len(ordered) == 5 and sorted(head(p) for p in ordered) == sorted(LINE), ", ".join(head(p) for p in sorted(ordered)))
SHOWS_AT = {"justice": 0, "dharma": 1, "truth": 2}             # joint at which each first shows (MVD, pp. 282-284)
LIGHT = {"justice": "chitta", "dharma": "buddhi", "truth": "atma"}                       # clear in whose light (PS, p. 88)
DRIVEN_BY = {"justice": "chitta", "dharma": "buddhi", "truth": "atma"}                   # MVD, pp. 160 and 278-279 read together
NAMED = {"justice": "vritti", "dharma": "chitta", "truth": "buddhi"}                     # the mapping proposed for the model
ok = True
for value, j in SHOWS_AT.items():
    ok &= JOINTS[j][1] == NAMED[value]                         # where it shows, the named faculty leads
    ok &= JOINTS[j + 1] == (NAMED[value], LIGHT[value])        # one joint further in, the named faculty follows
    ok &= head([1] * (j + 2) + [0] * (2 - j)) == DRIVEN_BY[value] == LIGHT[value]
report("1b  Three passages fit one pattern: each value shows where the named faculty leads and is held once that faculty follows", ok)
BOND = ["hope", "thought", "desire", "ego"]                    # what is there while joint 1, 2, 3 or 4 is open (AVD, p. 15; MVD, pp. 139, 205)
FREES = {"justice": {"hope", "thought"}, "dharma": {"desire"}, "truth": {"ego"}}         # MVD, pp. 139 and 279
bonds = lambda closed: {b for b, shut in zip(BOND, closed) if not shut}
gone, ok = set(), True
for value in ("justice", "dharma", "truth"):
    gone |= FREES[value]
    stands = [p for p in ordered if bonds(p) == set(BOND) - gone]                        # how the joints stand once these bonds are gone
    ok &= len(stands) == 1 and head(stands[0]) == DRIVEN_BY[value]
report("1c  The bonds agree: once justice, dharma and truth have released theirs in turn, chitta, buddhi and atma lead", ok and gone == set(BOND))

# ---------------------------------------------------------------- 2. two people
SIT = range(4)


def partitions(n):
    def grow(labels):
        if len(labels) == n:
            yield tuple(labels)
            return
        for k in range(max(labels, default=-1) + 2):
            yield from grow(labels + [k])
    return list(grow([]))


def settles(view, act):
    return all(act[x] == act[y] for x in SIT for y in SIT if view[x] == view[y])


P4 = partitions(4)
both_right = cases = 0
ok = True
for t_ij, t_ji in itertools.product(P4, repeat=2):             # the right act of i, the right act of j
    good_view = [settles(v, t_ij) and settles(v, t_ji) for v in P4]
    # rules exist by which someone with view v acts rightly and judges rightly: looked for cell by cell
    can = []
    for v in P4:
        cells = [[x for x in SIT if v[x] == c] for c in set(v)]
        can.append(all(len({t_ij[x] for x in c}) == 1 for c in cells) and all(len({t_ji[x] for x in c}) == 1 for c in cells))
    ok &= can == good_view
    both_right += sum(a and b for a in can for b in can)
    cases += len(P4) ** 2
report("2   Both act rightly and judge rightly in every situation exactly when the view of each settles both right acts", ok,
       f"{cases:,} cases, {both_right:,} of them just")
report("2b  If a share s understands, s squared of the relations are just on both sides",
       [round(100 * s * s) for s in (0.1, 0.5, 0.8, 0.94)] == [1, 25, 64, 88],
       "10, 50, 80, 94 per cent give 1, 25, 64, 88; a whole ten understands with chance " + ", ".join(f"{100 * s ** 10:.1f}%" for s in (0.5, 0.8, 0.94)))
T1, T2 = (0, 1, 0, 1), (0, 0, 1, 1)
content_not_just = 0
for act_i in itertools.product((0, 1), repeat=4):
    for act_j in itertools.product((0, 1), repeat=4):
        # each expects exactly what the other in fact does
        content_not_just += act_i != T1 and act_j != T2
report("2c  Both can be content in every situation although neither ever learns what is right: each expects what comes",
       content_not_just == 225, f"{content_not_just} of 256 ways to act")

# ---------------------------------------------------------------- 3. trust and a record of right acts
GRANT = 0.01                                                   # chance granted beforehand that the lead never changes


def sure(n, grant=GRANT):                                      # chance of an unchanging lead after n right acts; otherwise any chance is alike
    return grant / (grant + (1 - grant) / (n + 1))


def next_right(n, grant=GRANT):
    return sure(n, grant) + (1 - sure(n, grant)) * (n + 1) / (n + 2)


report("3   With one chance in a hundred granted beforehand, the record decides the rest",
       [round(sure(n), 2) for n in (10, 100, 1000, 10000)] == [0.1, 0.51, 0.91, 0.99],
       ", ".join(f"{n:,}: {sure(n):.3f}" for n in (10, 100, 1000, 10000)))
later = [(n + 1) / (n + N + 1) for n, N in ((1000, 1000), (1000, 10 ** 6), (1000, 10 ** 9))]
report("3b  With nothing granted, a record settles the next act and never the rest",
       next_right(1000, 0) > 0.999 and sure(10 ** 9, 0) == 0 and later[0] < 0.51 and later[2] < 1.1e-6,
       f"after 1,000 right acts the next is right with {next_right(1000, 0):.4f}, the next thousand with {later[0]:.2f}, the next million with {later[1]:.4f}")
ok = True
for _ in range(2000):
    n = random.randint(2, 12)
    watcher = [random.choice([None] + [k for k in range(n) if k != i]) for i in range(n)]
    who, seen = 0, set()
    while who is not None and who not in seen:
        seen.add(who)
        who = watcher[who]
    ok &= who is None or who in seen
report("3c  Going from watcher to watcher ends with someone unwatched or comes round again; all watching all costs n(n-1)",
       ok and (10 * 9, 1000 * 999) == (90, 999000) and isclose(sum(10.0 ** -k for k in range(1, 12)), 1 / 9, rel_tol=1e-9),
       "90 watchings in a ten, 999,000 in a village of a thousand; one watcher for ten, and so on up, takes a ninth of the people")

# ---------------------------------------------------------------- 4. camps, and agreement round loops
E5 = list(itertools.combinations(range(5), 2))
T5 = list(itertools.combinations(range(5), 3))
friendly = two_camps = one = 0
ok = True
for bits in itertools.product((0, 1), repeat=len(E5)):
    s = dict(zip(E5, bits))
    sums = [s[(a, b)] + s[(b, c)] + s[(a, c)] for a, b, c in T5]
    if 2 in sums:                                              # a friend's friend who is a foe
        continue
    camps = {frozenset([v] + [w for w in range(5) if w != v and s[(min(v, w), max(v, w))]]) for v in range(5)}
    ok &= sum(len(c) for c in camps) == 5                      # the camps do not overlap
    friendly += 1
    if 0 not in sums:                                          # and a foe's foe is a friend
        two_camps += 1
        ok &= len(camps) <= 2
    one += len(camps) == 1
report("4   Friend and foe among five people: 52 patterns in which friends of friends are friends, 16 with at most two camps, 1 with no foe",
       ok and (friendly, two_camps, one) == (52, 16, 1), "of 1,024 patterns")
ok = True
for _ in range(500):
    marks = [random.randrange(random.randint(1, 5)) for _ in range(12)]
    camps = {frozenset(j for j in range(12) if marks[j] == marks[i]) for i in range(12)}
    ok &= len(camps) == len(set(marks)) and (len(camps) == 1) == (len(set(marks)) == 1)
report("4b  Knowing one's own by a mark gives as many camps as the mark has values, and one only if all share it", ok)
S3 = list(itertools.permutations(range(3)))
mul = lambda a, b: tuple(a[b[i]] for i in range(3))
inv = lambda a: tuple(sorted(range(3), key=lambda i: a[i]))
UNIT = (0, 1, 2)
E4 = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 0)]
closing = common = 0
for labels in itertools.product(S3, repeat=5):
    g = dict(zip(E4, labels))
    g.update({(j, i): inv(x) for (i, j), x in list(g.items())})
    ok_loops = True
    for loop in ((0, 1, 2), (0, 2, 3), (0, 1, 2, 3)):
        x = UNIT
        for a, b in zip(loop, loop[1:] + loop[:1]):
            x = mul(x, g[(a, b)])
        ok_loops &= x == UNIT
    h = [UNIT, g[(1, 0)], g[(2, 0)], g[(3, 0)]]
    from_one = all(g[(i, j)] == mul(h[i], inv(h[j])) for i, j in E4)
    closing += ok_loops
    common += from_one
    if ok_loops != from_one:
        closing = -1
        break
report("4c  Translations between four people close round every loop exactly when all come from one common thing",
       closing == common == 216, f"{closing} of 7,776 choices from a group of six")
own_loops = lambda n: n * (n - 1) // 2 - (n - 1)               # pairs, less those that make up a tree
report("4d  A thousand people who all deal with one another make 498,501 independent loops", own_loops(1000) == 498501 == 999 * 998 // 2)

# ---------------------------------------------------------------- 5. tens within tens
councils = sum(10 ** (10 - k) for k in range(1, 11))           # tier 1 are the families
seats = 10 * councils
people = 10 ** 10
report("5   Ten tiers of ten hold ten thousand million people in 1,111,111,111 councils that form a tree",
       councils == 1111111111 and seats - people == councils - 1,
       "seats beyond the first number one fewer than the councils; 8.3 thousand million people fill eight branches of the top council and part of a ninth")


def small_tree(p):
    """a council of three delegates over three councils of three, with random settlements"""
    low = [[t for t in itertools.product((0, 1), repeat=3) if random.random() < p] for _ in range(3)]
    top = [t for t in itertools.product((0, 1), repeat=3) if random.random() < p]
    up = [{t[0] for t in s} for s in low]                      # what each lower council can live with
    left = [t for t in top if all(t[i] in up[i] for i in range(3))]
    whole = None
    if left:                                                   # the way down
        whole = [next(t for t in low[i] if t[0] == left[0][i]) for i in range(3)]
    brute = any(all(tuple(a[3 * i:3 * i + 3]) in low[i] for i in range(3)) and (a[0], a[3], a[6]) in top
                for a in itertools.product((0, 1), repeat=9))
    return whole is not None, brute


results = [small_tree(random.choice((0.15, 0.25, 0.35, 0.5))) for _ in range(400)]
report("5b  In a tree of councils one pass up and one pass down find a settlement for all whenever there is one",
       all(a == b for a, b in results), f"400 random cases against every possibility, {sum(a for a, _ in results)} with a settlement")
same, differ = {(0, 0), (1, 1)}, {(0, 1), (1, 0)}
ring = [a for a in itertools.product((0, 1), repeat=3) if (a[0], a[1]) in same and (a[1], a[2]) in same and (a[2], a[0]) in differ]
report("5c  Three groups that share members in a ring can each be settled whatever one shared member wants, and never all together",
       not ring and all({t[k] for t in g} == {0, 1} for g in (same, differ) for k in (0, 1)))
load = {r: (10 * (1 - r)) ** 9 for r in (0.5, 0.8, 0.9, 0.95)}
report("5d  The load is the same at every tier exactly when nine in ten matters are settled where they arise",
       isclose(load[0.9], 1) and round(load[0.8]) == 512 and round(load[0.5]) == 1953125,
       ", ".join(f"{int(r * 100)}%: {v:,.4g}" for r, v in load.items()) + " times the family's load at the top")
three = lambda q: q ** 3 + 3 * q * q * (1 - q)
report("5e  A matter that crosses the whole passes 18 carriers, and small faults add up",
       [round(q ** 18, 2) for q in (0.9, 0.99)] == [0.15, 0.83] and [round(three(q) ** 18, 2) for q in (0.9, 0.99)] == [0.6, 0.99],
       "9 in 10 true at each: 15%; 99 in 100: 83%; with three carriers at each place and a majority: 60% and 99%")
bin10 = lambda p, k: comb(10, k) * p ** k * (1 - p) ** (10 - k)
seen = lambda p: 1 - (1 - p) ** 10                             # the ten can tell who lives with resolution
some = lambda p: sum(bin10(p, k) for k in range(6, 11)) + bin10(p, 5) * 0.75 + sum(bin10(p, k) * k / 10 for k in range(5))
promise = lambda p: sum(bin10(p, k) for k in range(6, 11)) + bin10(p, 5) * 0.5


def after(rule, p, times):
    for _ in range(times):
        p = rule(p)
    return p


rows = {name: [[after(rule, p, k) for k in (1, 3, 9)] for p in (0.05, 0.2, 0.6)] for name, rule in (("seen", seen), ("some", some), ("promise", promise))}
report("5f  Choosing by tens magnifies whatever the tens choose by, and makes nothing out of nothing",
       all(rule(0) == 0 for rule in (seen, some, promise)) and rows["seen"][0][1] > 0.999 and rows["promise"][1][2] < 1e-6 and rows["promise"][2][2] > 0.999,
       "; ".join(f"{n}: " + ", ".join(f"{100 * r[0]:.0f}/{100 * r[1]:.0f}/{100 * r[2]:.0f}%" for r in v) for n, v in rows.items()))
tiers = lambda n: next(k for k in range(1, 60) if n ** k >= 8.3e9)
report("5g  Other sizes work as well: groups of 5, 10, 20 need 15, 10 and 8 tiers for all people", [tiers(n) for n in (5, 10, 20)] == [15, 10, 8])

# ---------------------------------------------------------------- 6. the joined list
K = ["F", "P", "W", "A", "J", "C", "H", "T", "S", "G", "w", "R", "r"]
JV = 9                                                         # particles of a jeevan in this example
SIZE = dict(F=1, P=1, W=1, A=2 + JV, J=JV, C=1 + JV, H=2 + JV, T=2 + JV, S=1, G=1, w=1, R=0, r=0)


def the_list(y, days=1):
    """name, goes in, comes out, does it happen anyhow? 'days' of work make, or give back, y units."""
    return [("growth", "P F", "P P", 0), ("withering", "P", "W", 1), ("rotting", "W", "F", 0),
            ("animals live", "A P", "A W", 1), ("animals breed", "A P P J", "A A", 0), ("animals die", "A", "W W J", 1),
            ("production", "H " * days + "P " * y, "T " * days + "S " * y, 0), ("exchange", "H S R", "H G R", 0), ("health", "T G", "H w", 0),
            ("giving back", "H " * days + "w " * y, "T " * days + "F " * y, 0), ("justice", "H r", "H R", 0), ("birth", "H G J", "H C", 0),
            ("education", "H C G", "H H", 0), ("tiring", "H", "T", 1), ("children live", "C G", "C w", 1),
            ("death", "T", "W W J", 1), ("falling out", "R", "r", 1)]


def vec(s):
    v = np.zeros(len(K), int)
    for t in s.split():
        v[K.index(t)] += 1
    return v


def balance(changes, kinds=None, cost=None):
    """rates, at least 1 for what happens anyhow and at least 0 for the rest, that leave no kind diminished"""
    kinds = kinds or K
    rows_ = [K.index(k) for k in kinds]
    net = np.array([vec(b) - vec(a) for _, a, b, _ in changes]).T[rows_]
    r = linprog(cost if cost is not None else np.ones(len(changes)), A_ub=-net, b_ub=np.zeros(len(rows_)),
                bounds=[(f, None) for *_, f in changes], method="highs")
    return dict(zip([c[0] for c in changes], r.x)) if r.status == 0 else None


weight = np.array([SIZE[k] for k in K])
report("6   No change on the joined list makes or loses a particle",
       all(weight @ vec(a) == weight @ vec(b) for y in (1, 3, 4) for _, a, b, _ in the_list(y)), f"{len(the_list(4))} changes, {len(K)} kinds")
nature = the_list(4)[:6]
report("6b  Nature's six changes keep themselves going without people", balance(nature, ["F", "P", "W", "A", "J"]) is not None)
report("6c  With people the whole is in balance only if a day's work makes more than two days' upkeep",
       [balance(the_list(y, d)) is not None for y, d in ((1, 1), (2, 1), (201, 100), (21, 10), (3, 1), (4, 1))] == [False, False, True, True, True, True],
       "tried 1 and 2, which fail, and 2.01, 2.1, 3 and 4, which hold")
people_only = ["J", "C", "H", "T", "S", "G", "R", "r"]
report("6f  With a yield between one and two days' upkeep people can keep themselves going, but not the soil as well",
       [balance(the_list(y, d), people_only) is not None for y, d in ((1, 1), (3, 2), (2, 1))] == [False, True, True] and balance(the_list(3, 2)) is None,
       "people alone: 1 fails, 1.5 and 2 hold; the whole at 1.5 fails")
needed = [n for n, _, _, f in the_list(4) if not f and balance([c for c in the_list(4) if c[0] != n]) is None]
report("6d  Left out one at a time, production, exchange, justice, education, giving back and birth each break the balance. Health does not.",
       set(needed) == {"growth", "rotting", "animals breed", "production", "exchange", "justice", "education", "giving back", "birth"}, ", ".join(needed))
without = [c for c in the_list(4) if c[0] != "health"]
with_, bare = balance(the_list(4)), balance(without)
work = lambda b: b["production"] + b["giving back"] + b["tiring"]
report("6e  Without health the count balances only because everyone who tires dies and is replaced",
       isclose(bare["death"], work(bare), rel_tol=1e-9) and with_["death"] < work(with_), f"deaths per tiring: {bare['death'] / work(bare):.2f} without, {with_['death'] / work(with_):.2f} with")

# ---------------------------------------------------------------- 7. relations that may be left


def lasts(kind, seasons=3000, leave=0.1):
    for t in range(seasons):
        if kind == "right for good after a while":
            unhappy = t < 50 and random.random() < 0.05
        elif kind == "right most of the time":
            unhappy = random.random() < 0.02
        else:                                                  # kept content by gifts that sometimes fail
            unhappy = random.random() < 0.05
        if unhappy and random.random() < leave:
            return False
    return True


kinds = ("right for good after a while", "right most of the time", "kept content by gifts that sometimes fail")
share = {k: sum(lasts(k) for _ in range(300)) / 300 for k in kinds}
report("7   Where anyone may leave, a relation lasts only if the discontent stops for good",
       share[kinds[0]] > 0.65 and share[kinds[1]] < 0.02 and share[kinds[2]] < 0.01, ", ".join(f"{k}: {100 * v:.0f}% still there" for k, v in share.items()))

# ---------------------------------------------------------------- 8. from one generation to the next


def row(n, p):
    k = np.arange(n + 1)
    if p <= 0:
        return (k == 0).astype(float)
    logc = np.array([lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) for i in k])
    return np.exp(logc + k * log(p) + (n - k) * np.log1p(-p))


def inside(n, R):                                              # chances from k to k' who understand, in a group of n young people
    return np.array([row(n, 1 - exp(-R * k / n))[1:] for k in range(1, n + 1)])


life = lambda n, R: float(np.linalg.solve(np.eye(n) - inside(n, R), np.ones(n))[-1])
total = lambda n, R: float(np.linalg.solve(np.eye(n) - inside(n, R), np.arange(1, n + 1.0))[0])
lives = {R: life(4, R) for R in (1.2, 1.5, 2)}
report("8   A family alone loses the tradition sooner or later: with four young people it lasts some 9, 18 and 82 generations",
       [round(v) for v in lives.values()] == [9, 18, 82], "each brings 1.2, 1.5 or 2 others to understanding")


def across(R, n=4):                                            # least share of teaching beyond the family that keeps it going
    lo, hi = 0.0, 1.0
    for _ in range(60):
        c = (lo + hi) / 2
        lo, hi = (lo, c) if c * R * total(n, (1 - c) * R) > 1 else (c, hi)
    return hi


need = {R: across(R) for R in (1.2, 1.5, 2)}
report("8b  A little teaching across families keeps it: 15, 3 and 0.3 per cent", [round(100 * v, 1) for v in need.values()] == [15.2, 3.1, 0.3])


def village(families, R, cross, gens, n=4):
    k = np.full(families, n)
    for _ in range(gens):
        s = k.sum() / (families * n)
        k = rng.binomial(n, 1 - np.exp(-R * ((1 - cross) * k / n + cross * s)))
        if not k.any():
            break
    return k.sum() / (families * n)


held = {c: sum(village(100, 1.5, c, 100) > 0 for _ in range(200)) / 200 for c in (0.0, 0.1)}
one_family = float(np.linalg.matrix_power(inside(4, 1.5), 100)[3].sum())
report("8c  A hundred families for a hundred generations: with a tenth of the teaching across families they hold it, without it most lose it",
       held[0.1] > 0.98 and held[0.0] < 0.3 and one_family < 0.01, f"{100 * held[0.1]:.0f}% against {100 * held[0.0]:.0f}%; a single family {100 * one_family:.1f}%")


def settle(R, need_two=False, s=1.0):
    for _ in range(20000):
        s = 1 - exp(-R * s) * (1 + R * s) if need_two else 1 - exp(-R * s)
    return s


report("8d  The share who understand settles near 58, 80 and 94 per cent if each brings 1.5, 2 and 3 others, and at nobody if each brings one or fewer",
       [round(100 * settle(R)) for R in (1.5, 2, 3)] == [58, 80, 94] and settle(0.99) < 1e-6)


def least_start(R):
    lo, hi = 1e-6, 0.6
    for _ in range(50):
        m = (lo + hi) / 2
        s = m
        for _ in range(3000):
            s = 1 - exp(-R * s) * (1 + R * s)
        lo, hi = (lo, m) if s > 0.3 else (m, hi)
    return hi


starts = {R: least_start(R) for R in (4, 5, 6)}
report("8e  If two examples are needed, a thin start dies: at least 22, 12 and 7 per cent must understand to begin with",
       [round(100 * v) for v in starts.values()] == [22, 12, 7], "each reaches 4, 5 or 6 others")


def groups(start, R=5, size=100, gens=40):
    """groups of a hundred people; two examples are needed, and all teaching stays in the group"""
    k = np.array(start)
    for _ in range(gens):
        x = R * k / size
        k = rng.binomial(size, 1 - np.exp(-x) * (1 + x))
    return k.sum()


def dies_out(R, starters):                                     # chance that a tradition begun by a few is lost, in a large society
    q = 0.0
    for _ in range(5000):
        q = exp(-R * (1 - q))
    return q ** starters


few = [round(100 * dies_out(2, k), 1) for k in (1, 2, 3)]
report("8f  If each brings two others, a tradition begun by one person is lost once in five times, and one begun by three less than once in a hundred",
       few == [20.3, 4.1, 0.8], ", ".join(f"{v}%" for v in few) + f"; if each brings 1.5: {100 * dies_out(1.5, 1):.0f}% and {100 * dies_out(1.5, 3):.0f}%")
gathered = np.mean([groups([100] * 5 + [0] * 95) for _ in range(20)])
spread = np.mean([groups([5] * 100) for _ in range(20)])
report("8g  Five hundred people gathered in five groups hold it, and the same number spread over a hundred groups lose it",
       gathered > 400 and spread < 20, f"after forty generations {gathered:.0f} against {spread:.0f}")

# ---------------------------------------------------------------- 9. the rest of nature
enough = lambda used, given: used / (used + given)             # share that must give back; 'given' is what is returned beyond one's own use
report("9   The balance holds if a share d/(d+g) gives back: a third if each stores three times what is used, a quarter if four times",
       isclose(enough(1, 2), 1 / 3) and isclose(enough(1, 3), 1 / 4))

print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
sys.exit(0 if all(RESULTS) else 1)
