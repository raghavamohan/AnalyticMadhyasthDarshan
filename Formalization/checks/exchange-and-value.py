"""Checks on exchange and value, for the book "A Formalization of Madhyasth Darshan" (Appendix C.3).

Run:  python exchange-and-value.py      (about ten seconds)
Needs numpy, scipy, networkx.

The worked village makes grain, cloth and tools. Its numbers are the book's own.
The unit of labour is one day's work. A[a][b] is the amount of good a used up in making one unit of good b.
"""
import itertools
import math
import random
import sys
from collections import deque
from fractions import Fraction as F

import networkx as nx
import numpy as np
from scipy.optimize import brentq, linprog

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261225)
rng = np.random.default_rng(20261225)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(("PASS  " if ok else "FAIL  ") + name + (("  |  " + detail) if detail else ""))


# ---------------------------------------------------------------- the worked village
GOODS = ("grain", "cloth", "tool")
A = [[F(1, 10), F(1, 5), F(0)],      # grain used up per sack, per length, per tool
     [F(0), F(0), F(0)],             # cloth
     [F(1, 20), F(1, 20), F(1, 10)]]  # tools worn out
DAYS = [F(4), F(5, 2), F(9)]
V = [F(5), F(4), F(10)]


def times(v, m):                     # row vector times matrix
    return [sum(v[a] * m[a][b] for a in range(len(v))) for b in range(len(m[0]))]


def village(k, top=0.9):
    """A random productive village with k goods."""
    m = rng.random((k, k)) * (rng.random((k, k)) < 0.6)
    radius = max(abs(np.linalg.eigvals(m)))
    if radius > 0:
        m *= rng.uniform(0.1, top) / radius
    return m, rng.uniform(0.2, 5, k)


def labour_value(m, days):
    return days @ np.linalg.inv(np.eye(len(days)) - m)


# ---------------------------------------------------------------- 1. the measure that comes from making
report("1   In the worked village a sack of grain takes 5 days in all, a length of cloth 4 and a tool 10",
       [x + y for x, y in zip(times(V, A), DAYS)] == V, "exact fractions")
ok, layers = True, []
part, total = DAYS[:], [F(0)] * 3
for _ in range(40):
    total = [x + y for x, y in zip(total, part)]
    layers.append(total)
    part = times(part, A)
ok = all(float(V[b] - total[b]) < 1e-12 for b in range(3)) and all(x <= y for x, y in zip(layers[0], layers[1]))
report("1b  The same numbers come from adding the days now, the days in what was used up, and so on back", ok,
       "after two layers: " + ", ".join(f"{g} {float(x):.2f}" for g, x in zip(GOODS, layers[1])))
ok = True
for _ in range(300):
    k = random.randint(1, 6)
    m, days = village(k)
    q = rng.random(k) * 10
    ok &= math.isclose(labour_value(m, days) @ (q - m @ q), days @ q, rel_tol=1e-9)
report("1c  The value of what is left after replacing what was used up equals the days worked", ok, "300 random villages")

ok, counts = True, [0, 0]
for _ in range(400):
    k = random.randint(1, 5)
    m, days = village(k)
    m = m * rng.uniform(0.3, 2.5)
    radius = max(abs(np.linalg.eigvals(m)))
    if abs(radius - 1) < 1e-3:
        continue
    v = np.linalg.solve((np.eye(k) - m).T, days)
    can = linprog(np.zeros(k), A_ub=m - np.eye(k), b_ub=-np.ones(k), bounds=[(0, None)] * k, method="highs").status == 0
    counts[int(radius < 1)] += 1
    ok &= (v > 0).all() == can == (radius < 1)
report("2   A positive value for every good exists exactly when the village can replace what it uses up", ok and min(counts) > 50,
       f"{counts[1]} villages that can and {counts[0]} that cannot")

ok = True
for _ in range(300):
    k, z = random.randint(1, 5), random.randint(0, 3)
    m, days = village(k)
    drawn = rng.random((z, k))        # materials of nature taken in each making
    rows = np.hstack([np.eye(k) - m.T, -days[:, None], -drawn.T])
    ok &= k + 1 + z - np.linalg.matrix_rank(rows, tol=1e-9) == 1 + z
report("2b  Making alone keeps one measure for labour and one more for each material of nature that is given a price", ok,
       "300 random villages; with nature beyond price, only labour is left")

# ---------------------------------------------------------------- 3. whose day counts as a day
ok = True
for _ in range(300):
    k, n = random.randint(1, 6), random.randint(1, 6)
    m, days = village(k)
    makes = {(random.randrange(n), b) for b in range(k)} | {(i, random.randrange(k)) for i in range(n)}
    makes |= {(random.randrange(n), random.randrange(k)) for _ in range(random.randint(0, 3))}
    rows = []
    for i, b in makes:                # value of b = value used up + (weight of family i's day) x days
        row = np.zeros(k + n)
        row[b] += 1
        row[:k] -= m[:, b]
        row[k + i] -= days[b]
        rows.append(row)
    free = k + n - np.linalg.matrix_rank(np.array(rows), tol=1e-9)
    g = nx.Graph([(("family", i), ("good", b)) for i, b in makes])
    ok &= free == nx.number_connected_components(g)
report("3   One value for one product leaves one free scale for each group of makers linked by goods they both make", ok,
       "300 random villages; where all are linked, everyone's day counts alike")
ok = True
for _ in range(300):
    k = random.randint(2, 5)
    first = [F(random.randint(1, 9)) for _ in range(k)]
    alike = random.random() < 0.5
    second = [x * F(3, 2) for x in first] if alike else [F(random.randint(1, 9)) for _ in range(k)]
    ratios = {y / x for x, y in zip(first, second)}
    rows = np.array([[0.0] * b + [1.0] + [0.0] * (k - b - 1) + [-float(first[b]), 0] for b in range(k)]
                    + [[0.0] * b + [1.0] + [0.0] * (k - b - 1) + [0, -float(second[b])] for b in range(k)])
    solvable = k + 2 - np.linalg.matrix_rank(rows, tol=1e-9) > 0
    ok &= solvable == (len(ratios) == 1)
report("3b  Two makers can both be paid their own days, with one value for each good, only if one is quicker by the same factor in all",
       ok, "300 random pairs of makers")

# ---------------------------------------------------------------- 4. what an even exchange keeps
ok = True
for k, n in itertools.product(range(1, 6), range(2, 6)):
    v = [random.randint(1, 9) for _ in range(k)]
    at = lambda a, i: a * n + i
    moves = []
    for a, b in itertools.permutations(range(k), 2):
        for i, j in itertools.combinations(range(n), 2):
            d = np.zeros(k * n)      # i gives v[b] of good a and gets v[a] of good b
            d[at(a, i)] -= v[b]
            d[at(a, j)] += v[b]
            d[at(b, i)] += v[a]
            d[at(b, j)] -= v[a]
            moves.append(d)
    keep = [np.array([1.0 * (a == c) for c in range(k) for _ in range(n)]) for a in range(k)]
    keep += [np.array([v[c] * (i == j) for c in range(k) for j in range(n)], float) for i in range(n)]
    moves = np.array(moves) if moves else np.zeros((1, k * n))
    ok &= np.allclose(moves @ np.array(keep).T, 0)
    ok &= k * n - np.linalg.matrix_rank(moves) == np.linalg.matrix_rank(np.array(keep)) == k + n - 1
report("4   Even exchange keeps the amount of each good and the value each family holds, and nothing else", ok,
       "every case with up to 5 goods and 5 families")


# ---------------------------------------------------------------- 5. what an even exchange can reach
def to_corner(x):
    """Bring a table of values (goods by families) to its corner form by even swaps between two families."""
    x = [row[:] for row in x]
    rows, cols, moves = list(range(len(x))), list(range(len(x[0]))), []
    while rows and cols:
        r, c = rows[0], cols[0]
        while True:
            j = next((j for j in cols[1:] if x[r][j] > 0), None)
            a = next((a for a in rows[1:] if x[a][c] > 0), None)
            if j is None or a is None:
                break
            step = min(x[r][j], x[a][c])
            for y, z, s in ((r, c, 1), (a, j, 1), (r, j, -1), (a, c, -1)):
                x[y][z] += s * step
            assert min(map(min, x)) >= 0
            moves.append((r, a, c, j, step))
        if j is None:
            rows.pop(0)
        else:
            cols.pop(0)
    return x, moves


def corner_table(r, c):              # the table with these sums that fills one corner first
    r, c, x, i, j = r[:], c[:], [[F(0)] * len(c) for _ in r], 0, 0
    while i < len(r) and j < len(c):
        s = min(r[i], c[j])
        x[i][j], r[i], c[j] = s, r[i] - s, c[j] - s
        if r[i] == 0:
            i += 1
        else:
            j += 1
    return x


ok, longest = True, 0
for _ in range(400):
    k, n = random.randint(2, 6), random.randint(2, 6)
    x = [[F(random.randint(0, 9)) for _ in range(n)] for _ in range(k)]
    r, c = [sum(row) for row in x], [sum(col) for col in zip(*x)]
    y, share = [[F(0)] * n for _ in range(k)], F(1, 3)
    for _ in range(3):               # a second table with the same sums, mixed from three corner tables
        p, s = random.sample(range(k), k), random.sample(range(n), n)
        t = corner_table([r[i] for i in p], [c[j] for j in s])
        for i, j in itertools.product(range(k), range(n)):
            y[p[i]][s[j]] += share * t[i][j]
    (end1, m1), (end2, m2) = to_corner(x), to_corner(y)
    longest = max(longest, len(m1) + len(m2))
    ok &= end1 == end2 == corner_table(r, c) and max(len(m1), len(m2)) <= (k + n) ** 2
report("5   Even exchange can turn any sharing into any other with the same amounts and the same value for each family", ok,
       f"400 random pairs of sharings, none needing more than {longest} exchanges between two families")


def tables(r, c):                    # every whole-number table with these sums
    if len(r) == 1:
        return [(tuple(c),)] if sum(c) == r[0] else []
    out = []
    for row in itertools.product(*(range(min(r[0], x) + 1) for x in c)):
        if sum(row) == r[0]:
            out += [(row,) + t for t in tables(r[1:], [x - y for x, y in zip(c, row)])]
    return out


ok, seen_tables = True, 0
for r, c in (((3, 2, 2), (2, 3, 2)), ((4, 4), (3, 3, 2)), ((2, 2, 2, 2), (3, 3, 2)), ((5, 1, 3), (3, 3, 3)), ((1, 1, 1, 1), (1, 1, 1, 1))):
    every = set(tables(list(r), list(c)))
    seen, queue = {next(iter(every))}, deque([next(iter(every))])
    while queue:
        t = queue.popleft()
        for a, b in itertools.permutations(range(len(r)), 2):
            for i, j in itertools.permutations(range(len(c)), 2):
                if t[a][i] and t[b][j]:
                    u = [list(row) for row in t]
                    u[a][i] -= 1
                    u[a][j] += 1
                    u[b][j] -= 1
                    u[b][i] += 1
                    u = tuple(map(tuple, u))
                    if u not in seen:
                        seen.add(u)
                        queue.append(u)
    ok &= seen == every
    seen_tables += len(every)
report("5b  With goods in pieces of equal value the same holds one piece at a time", ok, f"every one of {seen_tables} sharings in five small cases")
ok = True
for _ in range(400):
    k, n = random.randint(2, 5), random.randint(2, 5)
    v = [F(random.randint(1, 9)) for _ in range(k)]
    need = [[F(random.randint(0, 5)) for _ in range(n)] for _ in range(k)]      # goods by families
    spare = [F(random.randint(0, 6)) for _ in range(k)]
    extra = [F(random.randint(0, 9)) for _ in range(n)]                          # value each family has beyond its need
    scale = sum(a * b for a, b in zip(v, spare)) / sum(extra) if sum(extra) else F(0)
    extra = [e * scale for e in extra]
    if sum(extra) != sum(a * b for a, b in zip(v, spare)):
        continue
    rest = corner_table([a * b for a, b in zip(v, spare)], extra)
    after = [[need[a][i] + rest[a][i] / v[a] for i in range(n)] for a in range(k)]
    ok &= all(after[a][i] >= need[a][i] for a in range(k) for i in range(n))
    ok &= all(sum(v[a] * after[a][i] for a in range(k)) == sum(v[a] * need[a][i] for a in range(k)) + extra[i] for i in range(n))
report("5c  If the goods suffice and each family's value covers its need, even exchange can bring every family its need", ok,
       "400 random villages")

# ---------------------------------------------------------------- 6. gains cancel
ok, all_gain = True, 0
for _ in range(2000):
    k, n = random.randint(2, 5), random.randint(2, 6)
    v = [random.randint(1, 9) for _ in range(k)]
    gain = [0] * n
    for _ in range(random.randint(1, 30)):
        i, j = random.sample(range(n), 2)
        d = [random.randint(-5, 5) for _ in range(k)]                            # goods passing from j to i, on any terms
        gain[i] += sum(a * b for a, b in zip(v, d))
        gain[j] -= sum(a * b for a, b in zip(v, d))
    ok &= sum(gain) == 0
    all_gain += min(gain) > 0
report("6   By any one measure the gains of all families add up to nothing, so they never all gain", ok and all_gain == 0,
       "2,000 runs of exchanges on random terms")

# ---------------------------------------------------------------- 7. what loops can and cannot show
ok, wrong = True, 0
for _ in range(300):
    k = random.randint(3, 6)
    price = [F(random.randint(1, 20), random.randint(1, 5)) for _ in range(k)]   # any price list at all
    for size in range(3, k + 1):
        for loop in itertools.permutations(range(k), size):
            product = F(1)
            for a, b in zip(loop, loop[1:] + loop[:1]):
                product *= price[a] / price[b]
            ok &= product == 1
report("7   Every price list, just or not, passes the test of gaining nothing round any loop of exchanges", ok, "300 random lists, every loop")
ok = True
for _ in range(300):
    k = random.randint(2, 6)
    m, days = village(k)
    v = labour_value(m, days)
    fair = random.random() < 0.5
    price = v * rng.uniform(0.2, 5) if fair else v * rng.uniform(0.5, 2, k)
    # make b, sell it at this list, and buy good c: how many days' labour come back for each day put in?
    back = [price[b] / price[c] * v[c] / v[b] for b in range(k) for c in range(k)]
    ok &= np.allclose(back, 1) == fair
report("7b  A price list returns a day's labour for a day's labour in every good exactly when it is proportional to labour value", ok,
       "300 random villages")


# ---------------------------------------------------------------- 8. profit
def prices(m, days, up):             # prices when a day is paid 1 and a share up[b] is added to the cost of good b
    d = np.diag(1 + up)
    k = len(days)
    if max(abs(np.linalg.eigvals(m @ d))) >= 0.999:
        return None
    return days @ d @ np.linalg.inv(np.eye(k) - m @ d)


p = prices(np.array(A, float), np.array(DAYS, float), np.full(3, 0.1))
report("8   A mark-up of 10 per cent in the worked village gives grain 5.63, cloth 4.60 and a tool 11.12",
       [round(x, 2) for x in p] == [5.63, 4.60, 11.12],
       "a day's pay buys " + ", ".join(f"{float(V[b]) / p[b]:.3f} of a day in {GOODS[b]}" for b in range(3)))
ok, tried, equal = True, 0, 0
for _ in range(600):
    k = random.randint(1, 6)
    m, days = village(k, 0.6)
    up = rng.uniform(0, 0.5, k) * (rng.random(k) < 0.7)
    p = prices(m, days, up)
    if p is None:
        continue
    tried += 1
    v = labour_value(m, days)
    for b in range(k):
        buys = v[b] / p[b]
        ok &= buys <= 1 / (1 + up[b]) + 1e-12
        if not m[:, b].any():
            equal += 1
            ok &= math.isclose(buys, 1 / (1 + up[b]))
report("8b  With any mark-ups, a day's pay buys at most 1/(1 + mark-up) of a day's labour in each good", ok and equal > 50,
       f"{tried} random villages; exactly that much where no made good is used up")
ok, kinds = True, [0, 0]
for _ in range(300):
    k = random.randint(2, 5)
    m, days = village(k, 0.6)
    if random.random() < 0.5:                     # every good has the same proportion of past to present labour
        m = m + 0.05
        m *= 0.5 / max(abs(np.linalg.eigvals(m)))
        w, u = np.linalg.eig(m.T)
        days = np.abs(np.real(u[:, np.argmax(np.real(w))]))
    past = days @ m / days            # past labour one step back, per day of present labour
    special = past.max() - past.min() < 1e-9
    kinds[int(special)] += 1
    p = prices(m, days, np.full(k, 0.2))
    ratio = p / labour_value(m, days)
    ok &= special == (ratio.max() / ratio.min() < 1 + 1e-9)
report("8c  One mark-up for all also bends the rates, unless every good holds past and present labour in one proportion", ok and min(kinds) > 50,
       f"{kinds[1]} villages with one proportion and {kinds[0]} without")
p = prices(np.array(A, float), np.array(DAYS, float), np.full(3, 0.1))
report("8d  With the same mark-up for everyone, a tool worth 10 days brings its maker cloth worth 9.67 days",
       round(p[2] / p[1] * 4, 2) == 9.67, "value moves although all charge alike")
ok = True
for _ in range(300):
    k, r = random.randint(1, 5), random.uniform(0.01, 0.4)
    m, days = village(k, 0.6)
    p = prices(m, days, np.full(k, r))
    if p is None:
        continue
    layer, total = days.copy(), np.zeros(k)       # labour spent 0, 1, 2, ... makings before the good was finished
    for step in range(1, 3000):
        total += (1 + r) ** step * layer
        layer = layer @ m
        if layer.max() * (1 + r) ** (step + 1) < 1e-12:
            break
    ok &= np.allclose(p, total, rtol=1e-6)
report("8e  One mark-up for all is charged on each day of labour once for every making it has passed through", ok, "300 random villages")
a = np.array(A, float)
top = 1 / max(abs(np.linalg.eigvals(a)))
fine = all((np.array(DAYS, float) @ np.linalg.inv(np.eye(3) / (1 + r) - a) > 0).all() for r in np.arange(0, 8.95, 0.05))
over = np.array(DAYS, float) @ np.linalg.inv(np.eye(3) / 10.2 - a)
report("8f  In the worked village every mark-up below 900 per cent gives a consistent price list, and none above does", abs(top - 10) < 1e-6 and fine and (over < 0).any(),
       "nothing in the makings singles out one of them, except none at all")

# ---------------------------------------------------------------- 9. which method wins
ok, switches = True, 0
for _ in range(150):
    k = random.randint(2, 4)
    m, days = village(k, 0.5)
    methods = [[(m[:, b], days[b])] + [(m[:, b] * rng.uniform(0.3, 1.6, k), days[b] * rng.uniform(0.4, 1.6)) for _ in range(3)] for b in range(k)]
    ends = []
    for _ in range(4):
        use = [0] * k
        v = labour_value(m, days)
        while True:
            better = [(b, c) for b in range(k) for c in range(4) if v @ methods[b][c][0] + methods[b][c][1] < v[b] - 1e-10]
            if not better:
                break
            b, c = random.choice(better)
            use[b] = c
            new = labour_value(np.array([methods[x][use[x]][0] for x in range(k)]).T, np.array([methods[x][use[x]][1] for x in range(k)]))
            ok &= (new <= v + 1e-9).all() and new[b] < v[b]
            v, switches = new, switches + 1
        ends.append(v)
    ok &= all(np.allclose(e, ends[0]) for e in ends)
report("9   Taking up whatever method costs fewer days never makes any good dearer, and the end does not depend on the order", ok,
       f"150 random villages, 4 random orders each, {switches} changes of method")
tool, r = 10, 0.5
older, newer = dict(tool=1, days=1), dict(tool=0.5, days=7)
labour = [x["tool"] * tool + x["days"] for x in (older, newer)]
cost = [x["tool"] * tool * (1 + r) + x["days"] for x in (older, newer)]
report("9b  With a profit of 50 per cent, a method that takes 12 days can win over one that takes 11",
       labour == [11, 12] and cost[1] < cost[0], f"cost in days' pay {cost[0]:g} against {cost[1]:g}")

# ---------------------------------------------------------------- 10. even only on average
states = [s for s in itertools.product(range(7), repeat=3) if sum(s) == 6]
index = {s: i for i, s in enumerate(states)}
M, rhs = np.eye(len(states)), np.zeros((len(states), 3))
for s in states:
    live = [i for i in range(3) if s[i]]
    if len(live) == 1:
        rhs[index[s], live[0]] = 1
        continue
    pairs = [(i, j) for i in live for j in live if i != j]
    for i, j in pairs:
        t = list(s)
        t[i] += 1
        t[j] -= 1
        M[index[s], index[tuple(t)]] -= 1 / len(pairs)
end = np.linalg.solve(M, rhs)
report("10  If exchanges are even only on average, one family ends with everything, each with a chance equal to its first share",
       all(np.allclose(end[index[s]], np.array(s) / 6) for s in states), "exact, three families and six units, all 28 starts")
hold = [1.0] * 12
for step in range(400_000):
    i, j = random.sample(range(12), 2)
    stake = 0.2 * min(hold[i], hold[j]) * random.choice((1, -1))
    hold[i] += stake
    hold[j] -= stake
report("10b The same with stakes that are a fifth of what the poorer family has", max(hold) / sum(hold) > 0.99,
       f"twelve equal families, 400,000 fair meetings: the richest holds {100 * max(hold) / sum(hold):.2f} per cent")
report("10c A holding that grows by 5 per cent a year passes from a thousandth of the whole to all of it in 142 years",
       math.ceil(math.log(1000) / math.log(1.05)) == 142)

# ---------------------------------------------------------------- 11. prosperity
ok = True
for _ in range(200):
    k = random.randint(1, 5)
    m, days = village(k)
    need = rng.random(k) * 5
    least = linprog(days, A_ub=m - np.eye(k), b_ub=-need, bounds=[(0, None)] * k, method="highs")
    ok &= math.isclose(least.fun, labour_value(m, days) @ need, rel_tol=1e-7)
report("11  The least work that covers a need is the labour value of that need", ok, "200 random villages, by linear programming")
ok, both = True, [0, 0]
for _ in range(400):
    k = random.randint(1, 5)
    m, days = village(k)
    v = labour_value(m, days)
    per_day = rng.random(k)          # goods that renew one day's work
    per_day *= rng.uniform(0.4, 1.6) / (v @ per_day)
    if abs(v @ per_day - 1) < 1e-3:
        continue
    over = max(abs(np.linalg.eigvals(m + np.outer(per_day, days)))) < 1
    ok &= over == (v @ per_day < 1)
    both[int(over)] += 1
report("11b The round of work and goods leaves something over exactly when a day's needs hold less than a day's labour", ok and min(both) > 50,
       f"{both[1]} villages with something over, {both[0]} without")

need = np.array([20.0, 10.0, 2.0])
plan = np.linalg.solve(np.eye(3) - np.array(A, float), need)
split = plan * np.array(DAYS, float) / (np.array(V, float) @ need)
report("11c In the worked village a season's need of 20 sacks, 10 lengths and 2 tools holds 160 days", np.isclose(np.array(V, float) @ need, 160)
       and [round(100 * x) for x in split] == [61, 16, 23] and 4 * (200 - 160) == 160,
       "of a hundred families 61 grow grain, 16 weave and 23 make tools; four that work 200 days can carry a fifth that cannot work")

# ---------------------------------------------------------------- 12. benefit without profit
ok = True
for _ in range(5000):
    a1, b1, a2, b2 = (F(random.randint(1, 12)) for _ in range(4))                # days per unit: first and second party
    y = a1 / b2                      # the first gives one unit of a and gets y of b, a day for a day
    saves = a1 < b1 * y and b2 * y < a2
    ok &= saves == (a1 < a2 and b2 < b1)
report("12  A day for a day, both sides save work exactly when each gives what it makes in fewer days than the other", ok, "5,000 random pairs")
ok, always = True, 0
for _ in range(5000):
    a1, b1, a2, b2, w1, w2 = (F(random.randint(1, 12)) for _ in range(6))
    va, vb = w1 * a1 + w2 * a2, w1 * b1 + w2 * b2                                # one value for each good, the same weights for both
    if a1 * b2 == a2 * b1:
        continue
    y = va / vb
    one_way = a1 < b1 * y and b2 * y < a2                                        # first gives a and gets b
    other_way = b1 * y < a1 and a2 < b2 * y                                      # first gives b and gets a
    ok &= one_way != other_way
    always += 1
report("12b At one common value for each good, both sides save work whenever their relative paces differ", ok, f"{always:,} random pairs")
ok = True
for _ in range(1000):
    n, k = random.randint(2, 6), random.randint(2, 4)
    pace = [[F(random.randint(1, 9)) for _ in range(k)] for _ in range(n)]
    v = [sum(col) for col in zip(*pace)]
    for a, b in itertools.combinations(range(k), 2):
        ratio = [row[a] / row[b] for row in pace]
        if len(set(ratio)) > 1:
            ok &= min(ratio) < v[a] / v[b] < max(ratio)
report("12c With many families, some two can always both save work at the common value unless all have the same relative pace", ok, "1,000 random villages")
ok = True
for _ in range(3000):
    a1, b1, a2, b2 = (F(random.randint(1, 12)) for _ in range(4))
    if a1 * b2 == a2 * b1:
        continue
    y = (2 / (1 / a1 + 1 / a2)) / (2 / (1 / b1 + 1 / b2))                        # values by the rule for wheat, equal days in each good
    ok &= (a1 < b1 * y and b2 * y < a2) != (b1 * y < a1 and a2 < b2 * y)
report("12e The same is true when the common values are found by the rule for wheat", ok, "3,000 random pairs, equal days given to each good")
ok = True
for _ in range(3000):
    a1, b1, a2, b2 = (F(random.randint(1, 12)) for _ in range(4))
    x, y = b1 + b2, a1 + a2                                                    # x of one good for y of the other, even at the plain averages
    ok &= b1 * y - a1 * x == a2 * x - b2 * y
report("12f At the plain average of the two sides' labour, both save exactly the same number of days", ok, "3,000 random pairs, exact fractions")
cloth, wine = dict(England=100, Portugal=90), dict(England=120, Portugal=80)
y = F(wine["Portugal"], cloth["England"])                                        # cloth for one wine, a day for a day
vw, vc = F(sum(wine.values()), 2), F(sum(cloth.values()), 2)
z = vw / vc                                                                      # cloth for one wine at the common value
report("12d Ricardo's figures: a day for a day Portugal loses, and at a common value both save",
       cloth["Portugal"] * y < wine["Portugal"] and cloth["Portugal"] * z > wine["Portugal"] and cloth["England"] * z < wine["England"],
       f"day for day Portugal gives 80 days for cloth it makes in {float(cloth['Portugal'] * y):g}; "
       f"at common values it saves {float(cloth['Portugal'] * z - 80):.1f} and England {float(120 - cloth['England'] * z):.1f}")


# ---------------------------------------------------------------- 13. margin and store
def shortfall(dist, u, top):
    """Chance that a store u ever falls below nothing before it reaches top; dist: yearly result -> chance."""
    n = top + 1
    mat, right = np.eye(n), np.zeros(n)
    for s in range(n):
        for x, pr in dist.items():
            if s + x < 0:
                right[s] += pr
            elif s + x < n:
                mat[s, s + x] -= pr
    return np.linalg.solve(mat, right)[u]


def pooled(dist, n):
    out = {0: 1.0}
    for _ in range(n):
        new = {}
        for (x, a), (y, b) in itertools.product(out.items(), dist.items()):
            new[x + y] = new.get(x + y, 0) + a * b
        out = new
    return out


ok_one, ok_pool, ok_first, trials = True, True, True, 0
while trials < 25:
    w = (rng.random(7) + 0.02) * np.linspace(0.6, 1.4, 7)      # results from -3 to 3, good years a little likelier
    dist = {x: float(q) for x, q in zip(range(-3, 4), w / w.sum())}
    mean = sum(x * q for x, q in dist.items())
    if mean < 0.15:
        continue
    kappa = brentq(lambda s: sum(q * math.exp(-s * x) for x, q in dist.items()) - 1, 1e-6, 50)
    together = pooled(dist, 6)
    for u in (0, 4, 10):
        bound = math.exp(-kappa * u) + 1e-9
        ok_one &= shortfall(dist, u, 400) <= bound
        ok_pool &= shortfall(together, u, 500) <= bound
    ok_first &= shortfall(dist, 0, 400) >= sum(q for x, q in dist.items() if x < 0) - 1e-12
    trials += 1
report("13  With a margin, the chance that the store ever runs out falls off at least as fast as exp(-k x store)", ok_one,
       f"{trials} random patterns of good and bad years")
report("13b Six families with one common store are as safe, by the same bound, as one family with a store of that size", ok_pool,
       "good and bad years independent between families")
even = {-2: 0.15, -1: 0.2, 0: 0.3, 1: 0.2, 2: 0.15}
fails = [shortfall(even, 10, top) for top in (100, 400, 1600)]
report("13c Without a margin a store runs out sooner or later, and without a store the first bad year is enough", fails[0] < fails[1] < fails[2] and fails[2] > 0.99
       and ok_first, "chance of running out before the store reaches 100, 400, 1600: " + ", ".join(f"{x:.3f}" for x in fails))

good, bad, rare = 560 / 9, -160, 0.1                                            # days over in a good year, short in a bad one
kappa = brentq(lambda s: (1 - rare) * math.exp(-s * good) + rare * math.exp(-s * bad) - 1, 1e-6, 0.1)
store = math.log(100) / kappa
runs, short = 20_000, 0
hold = np.full(runs, float(round(store)))
alive = np.ones(runs, bool)
for _ in range(400):
    hold += np.where(rng.random(runs) < rare, bad, good)
    alive &= hold >= 0
report("13d A family 40 days a year to the good on average, with one year in ten 160 days short", abs((1 - rare) * good + rare * bad - 40) < 1e-9
       and 1 - alive.mean() <= 0.01, f"a store of {store:.0f} days keeps the chance of ever running out below 1 in 100; simulated {1 - alive.mean():.4f}")

# ---------------------------------------------------------------- 14. the rule for wheat
mid = {"mean": lambda q: sum(q) / len(q), "median": lambda q: (sorted(q)[(len(q) - 1) // 2] + sorted(q)[len(q) // 2]) / 2,
       "middle of the extremes": lambda q: (min(q) + max(q)) / 2}
ok, off = True, {k: 0 for k in mid}
for _ in range(2000):
    n, work = random.randint(3, 9), F(random.randint(5, 50))
    q = [F(random.randint(5, 40)) for _ in range(n)]
    average = sum(q) / n
    for name, f in mid.items():
        value = work / f(q)
        net = sum(value * x - work for x in q)
        ok &= net == n * work * (average / f(q) - 1)
        off[name] += net != 0
    per_sack = sum(work / x for x in q) / n
    ok &= per_sack >= work / average and (per_sack == work / average) == (len(set(q)) == 1)
report("14  Of the middle points, only the mean of the harvests gives the wheat exactly the days that went into it", ok and off["mean"] == 0
       and min(off["median"], off["middle of the extremes"]) > 1500, "2,000 random villages with equal work; averaging days per sack gives too much")
harvest = [16, 20, 30]
value = F(100, 22)
report("14b Three fields of 100 days each yielding 16, 20 and 30 sacks", [round(float(value * x - 100), 1) for x in harvest] == [-27.3, -9.1, 36.4]
       and sum(value * x - 100 for x in harvest) == 0, "mean 22 sacks, value 4.55 days; gains -27.3, -9.1 and +36.4 days")
credited = [float(100 / f([F(x) for x in harvest]) * sum(harvest)) for f in mid.values()]
credited += [sum(100 / x for x in harvest) / 3 * sum(harvest), 100 / min(harvest) * sum(harvest)]
report("14d Days credited to the 300 days' wheat by five rules", [round(x) for x in credited] == [300, 330, 287, 321, 412],
       "mean 300, median 330, middle of the extremes 287, average of days per sack 321, poorest field 412")
ok = True
for _ in range(300):
    n = random.randint(2, 6)
    soil, grower = [F(random.randint(1, 9)) for _ in range(n)], [F(random.randint(1, 9)) for _ in range(n)]
    totals = [sum(g * s for s in soil) for g in grower]                         # every grower works every field for one season
    ok &= all(totals[i] / totals[j] == grower[i] / grower[j] for i in range(n) for j in range(n))
report("14c If every grower works every field in turn, the soil drops out and the growers' own part remains", ok, "300 random villages")

# ---------------------------------------------------------------- 15. when work gets easier
ok = True
for _ in range(300):
    k = random.randint(1, 6)
    m, days = village(k)
    m2, days2 = m * rng.uniform(0.5, 1, (k, k)), days * rng.uniform(0.5, 1, k)
    v, v2, stock = labour_value(m, days), labour_value(m2, days2), rng.random(k) * 10
    ok &= (v2 <= v + 1e-12).all()
    claims, worth = v @ stock, v2 @ stock
    ok &= claims >= worth and math.isclose(claims - worth, (v - v2) @ stock, rel_tol=1e-9, abs_tol=1e-9)
report("15  Better methods never raise a labour value, and claims written in days then exceed the goods in the store", ok, "300 random villages")
v2 = labour_value(np.array(A, float), np.array([3.1, 2.5, 9.0]))
report("15b In the worked village, grain made in 3.1 days in place of 4 falls from 5 to 4 days, and cloth from 4 to 3.8",
       np.allclose(v2, [4, 3.8, 10]), "100 sacks in the store, entered at 500 days, are then worth 400")
report("15c A family's need for the season then falls from 160 days to 138, and its margin rises from 40 days to 62", np.isclose(v2 @ [20, 10, 2], 138),
       "20 sacks at 4, 10 lengths at 3.8 and 2 tools at 10")

# ---------------------------------------------------------------- 16. the exchange-reserve
ok = True
for k, n in itertools.product(range(2, 8), range(2, 8)):
    star = nx.star_graph(n)
    ok &= nx.cycle_basis(star) == [] and star.number_of_edges() == n
    ok &= len(nx.cycle_basis(nx.complete_graph(k))) == (k - 1) * (k - 2) // 2
ok &= nx.is_tree(nx.balanced_tree(10, 3))                                      # families, villages, clusters, districts
report("16  A village that deals only with one reserve has no loop of exchanges, so no loop can show a wrong price", ok,
       "with 10 goods: 10 prices in place of 45 rates")
carry = F(1, 2)                      # days spent in storing and carrying one sack
sold, bought = 100 * V[0], 100 * (V[0] + carry)
report("16b The reserve can pay for its own work without profit by counting it as work", bought - sold == 100 * carry,
       "100 sacks come in at 5 days and go out at 5.5; the half day each is what storing and carrying took")
ok = True
for _ in range(200):
    k = random.randint(2, 6)
    p, w = [F(random.randint(1, 50)) for _ in range(k)], F(random.randint(1, 9))
    ok &= all(p[a] / p[b] == (p[a] / w) / (p[b] / w) for a in range(k) for b in range(k))
report("16c Counting currency in days in place of days in currency changes no rate between goods", ok, "200 random price lists")

inside, outside = float(V[2] / V[1]), prices(np.array(A, float), np.array(DAYS, float), np.full(3, 0.1))
outside = outside[2] / outside[1]    # lengths of cloth for one tool, at labour value and in a market with 10 per cent profit
stock, trader, rounds = 1000.0, 100.0, 0
while stock > 0:
    taken = min(stock, trader / outside * inside)                                # tools bought outside, cloth taken for them inside
    trader += taken - taken / inside * outside
    stock -= taken - 0
    rounds += 1
report("16d A reserve that keeps labour values beside a market with other rates is emptied of what it holds cheap", rounds < 15 and trader > 100,
       f"a tool brings {inside:.2f} lengths inside and costs {outside:.2f} outside; 1,000 lengths are gone after {rounds} rounds")

# ---------------------------------------------------------------- 17. what the labour account does not see
ok = True
for _ in range(300):
    k = random.randint(1, 6)
    m, days = village(k)
    ore = rng.random(k) * (rng.random(k) < 0.7)
    q = rng.random(k) * 10
    ok &= math.isclose(ore @ np.linalg.inv(np.eye(k) - m) @ (q - m @ q), ore @ q, rel_tol=1e-9, abs_tol=1e-9)
report("17  The same sum gives, for each material, how much was drawn from the earth for each good", ok, "300 random villages")
need, families, work = [20, 10, 2], 100, 200
used = sum(float(V[b]) * need[b] for b in range(3))
ore = np.array([0, 0, 5.0]) @ np.linalg.inv(np.eye(3) - np.array(A, float))      # five measures of ore in each tool
drawn = families * float(ore @ np.array(need))
years = 50_000 / drawn
report("17b A village can be prosperous every year by the labour account while its ore runs out", used == 160 < work and 10 < years < 40,
       f"need {used:g} days, work {work}; {drawn:.0f} measures of ore a year, 50,000 gone in {years:.0f} years")
change = {"gift": (-4, 4), "helplessness": (-4, 4), "ignorance": (-4, 4)}        # what each of the two families' accounts show
right = {"gift": "right", "helplessness": "wrong", "ignorance": "wrong"}
rules = [dict(zip({c for c in change.values()}, verdict)) for verdict in itertools.product(("right", "wrong"), repeat=len(set(change.values())))]
report("18  No rule that sees only the accounts can tell a gift from what is taken from the helpless or the ignorant",
       not any(all(rule[change[s]] == right[s] for s in change) for rule in rules), "every rule on the accounts tried")

# ---------------------------------------------------------------- 19. kept and copied
teach = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0], [0, 0, 1]], float)           # families that know, after teaching less before
give = np.array([[-1, 1, 0], [0, -1, 1], [1, 0, -1]], float)                    # a good handed on
report("19  A good handed on is kept in number, and a method taught is not", np.linalg.matrix_rank(give) == 2 and np.allclose(give.sum(1), 0)
       and np.linalg.matrix_rank(teach) == 3, "one kept count for goods, none for methods")
ok = True
for _ in range(300):
    k = random.randint(2, 6)
    v, e = [F(random.randint(1, 20)) for _ in range(k)], F(random.randint(1, 20), random.randint(1, 20))
    ok &= all((e * v[a]) / (e * v[b]) == v[a] / v[b] for a in range(k) for b in range(k))
    seen_a, seen_b = v[:], v[:]
    seen_a[0], seen_b[1] = e * v[0], v[1] / e
    ok &= seen_a[0] / seen_a[1] == seen_b[0] / seen_b[1]
report("20  Over-valuing all goods alike changes no rate, and over-valuing one against another is under-valuing the other", ok, "300 random lists")
cement, gold, rice = F(100, 1), F(4000, 40), (F(5 * 5, 1), F(5 * 35, 1))
report("20b The three goods in the text: cement and gold both rose a hundredfold in currency, rice between 25 and 175 times",
       cement == gold == 100 and rice == (25, 175), "rates between cement and gold unchanged, those with rice changed")

# ---------------------------------------------------------------- 21. where making does not settle the measure
one = np.array([[1.0, 1.0]])                                                     # one way of keeping sheep: a day gives one wool and one meat
two = np.array([[6 - 5, 1 - 0], [3 - 0, 12 - 10]], float)                       # Steedman's two processes, net of what they use up
both_values = np.linalg.solve(two, np.array([1.0, 1.0]))
report("21  When one making yields two goods, it fixes only the value of the two together", 2 - np.linalg.matrix_rank(one) == 1)
report("21b Two such makings can fix both values and may make one negative", np.allclose(both_values, [-1, 2]), "Steedman's figures: -1 and 2")
learn, teach_days, life = 600, 300, 9000
report("21c A trained day counted as a day and its share of learning and teaching", math.isclose(1 + (learn + teach_days) / life, 1.1),
       "600 days of learning and 300 of teaching over 9,000 days of work: 1.1 days")

print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
sys.exit(0 if all(RESULTS) else 1)
