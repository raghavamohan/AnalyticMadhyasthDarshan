"""Checks on completion and jeevan, for the book "A Formalization of Madhyasth Darshan" (Appendix C.4).

Run:  python completion-and-jeevan.py      (about fifteen seconds)
Needs networkx and sympy.

The sizes of the bodies and of the complete atom below are the book's own. The texts do not give them.
"""
import itertools
import random
import sys
from fractions import Fraction as F

import networkx as nx
import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261225)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(("PASS  " if ok else "FAIL  ") + name + (("  |  " + detail) if detail else ""))


# ---------------------------------------------------------------- the small list: matter, plants, two bodies, one complete atom
N_STAR = 5                                                     # particles of the complete atom in this example
Q = ["animal", "deluded", "discerning", "deific", "divine"]    # conditions, grouped in cycles by the glossary
STEPS = [("animal", "deluded"), ("deluded", "animal"),         # the second cycle, both ways
         ("deluded", "discerning"),                            # one way
         ("discerning", "deific"), ("deific", "discerning"),   # the third cycle, both ways
         ("deific", "divine")]                                 # one way
SIZE = {"matter": 1, "plant": 6, "animal body": 20, "human body": 40, "animal remains": 20, "human remains": 40}
BODIES = {"animal body": Q[:2], "human body": Q}
COMMON = [                                                     # name, goes in, comes out, where the particles go
    ("growth", {"matter": 6}, {"plant": 1}, {"matter": {"plant"}}),
    ("rotting", {"plant": 1}, {"matter": 6}, {"plant": {"matter"}}),
    ("an animal body forms", {"plant": 4}, {"animal body": 1, "matter": 4}, {"plant": {"animal body", "matter"}}),
    ("a human body forms", {"plant": 7}, {"human body": 1, "matter": 2}, {"plant": {"human body", "matter"}}),
    ("remains fall apart", {"animal remains": 1}, {"matter": 20}, {"animal remains": {"matter"}}),
    ("remains fall apart", {"human remains": 1}, {"matter": 40}, {"human remains": {"matter"}}),
]
COMPLETION = ("completion", {"matter": N_STAR}, {"J animal": 1}, {"matter": {"J animal"}})


def the_list(pair_is_one_kind):
    size, out = dict(SIZE), list(COMMON)
    for q in Q:
        size["J " + q] = N_STAR
    for body, levels in BODIES.items():
        remains = body.split()[0] + " remains"
        for q in levels:
            free = "J " + q
            if pair_is_one_kind:
                pair = body + " with J " + q
                size[pair] = size[body] + N_STAR
                out.append(("joining", {body: 1, free: 1}, {pair: 1}, {body: {pair}, free: {pair}}))
                out.append(("parting", {pair: 1}, {remains: 1, free: 1}, {pair: {remains, free}}))
            else:
                living, joined = "living " + body, free + ", joined"
                size[living], size[joined] = size[body], N_STAR
                out.append(("joining", {body: 1, free: 1}, {living: 1, joined: 1}, {body: {living}, free: {joined}}))
                out.append(("parting", {living: 1, joined: 1}, {remains: 1, free: 1}, {living: {remains}, joined: {free}}))
        for q, r in STEPS:
            if q in levels and r in levels:
                a, b = (body + " with J " + q, body + " with J " + r) if pair_is_one_kind else ("J " + q + ", joined", "J " + r + ", joined")
                change = ("change of condition", {a: 1}, {b: 1}, {a: {b}})
                if change not in out:
                    out.append(change)
    return size, out


def kept(size, changes):
    kinds = sorted({k for _, a, b, _ in changes for k in [*a, *b]})
    for _, a, b, _ in changes:
        assert sum(size[k] * n for k, n in a.items()) == sum(size[k] * n for k, n in b.items())
    m = sp.Matrix([[b.get(k, 0) - a.get(k, 0) for k in kinds] for _, a, b, _ in changes])
    return kinds, m


def is_kept(count, kinds, m):
    return all(x == 0 for x in m * sp.Matrix([count(k) for k in kinds]))


size, base = the_list(False)
kinds, m0 = kept(size, base)
_, m1 = kept(size, base + [COMPLETION])
particles = lambda k: size[k]
jeevans = lambda k: int(k.startswith("J "))
pairing = lambda k: int(k.startswith("living ")) - int(k.endswith(", joined"))
free0, free1 = len(kinds) - m0.rank(), len(kinds) - m1.rank()
report("1   Without completion three counts are kept: particles, jeevans, and joined bodies less joined jeevans",
       free0 == 3 and all(is_kept(c, kinds, m0) for c in (particles, jeevans, pairing)), f"{len(kinds)} kinds, {m0.rows} changes")
report("1b  With completion the number of jeevans is no longer kept, and nothing takes its place",
       free1 == 2 and is_kept(particles, kinds, m1) and is_kept(pairing, kinds, m1) and not is_kept(jeevans, kinds, m1))

ok, most = True, 0
allc = base + [COMPLETION]
for _ in range(300):
    stock = random.randint(60, 200)
    x = {k: 0 for k in kinds}
    x["matter"] = stock
    done = 0
    for _ in range(250):
        can = [c for c in allc if all(x[k] >= n for k, n in c[1].items())]
        if not can:                                            # all the matter has gone into complete atoms
            break
        name, a, b, _go = random.choice(can)
        before = sum(x[k] for k in kinds if jeevans(k))
        for k, n in a.items():
            x[k] -= n
        for k, n in b.items():
            x[k] += n
        done += name == "completion"
        after = sum(x[k] for k in kinds if jeevans(k))
        living = sum(x[k] for k in kinds if k.startswith("living "))
        ok &= after >= before and living <= after and sum(size[k] * x[k] for k in kinds) == stock
    ok &= done == sum(x[k] for k in kinds if jeevans(k)) and done * N_STAR <= stock
    most = max(most, done)
report("1c  In 300 random courses jeevans never become fewer, there are never more living bodies than jeevans, "
       "and completions stop at stock / size", ok, f"most completions in one course: {most}")


# ---------------------------------------------------------------- 2. the step into completeness
def fewest(c, p, o):
    """Fewest particles that change place on the way from (c, p) to (1, o): c-1 leave the centre, t of them into orbit."""
    return min((c - 1) + abs(o - p - t) for t in range(c))


near = [(c, p, o) for o in range(4, 61) for c in range(1, o + 5) for p in range(1, c + 1) if fewest(c, p, o) <= 1]
least = {o: min(fewest(c, p, o) for c in range(1, o + 5) for p in range(1, c + 1)) for o in range(4, 61)}
report("2   No atom with at least as many particles at the centre as in orbit is one particle away from completeness",
       not near, "one at the centre and 4 to 60 in orbit")
report("2b  The fewest particles that must change place at once is half of (those in orbit less one), rounded up",
       all(v == -(-(o - 1) // 2) for o, v in least.items()), f"4 in orbit: {least[4]}; 60 in orbit: {least[60]}")
nearest = {o: [(c, p) for c in range(1, o + 5) for p in range(1, c + 1) if fewest(c, p, o) == least[o]] for o in least}
report("2c  The nearest atoms have as many particles as the complete one, or one more or fewer, and about half stand at the centre",
       all(abs(c + p - (o + 1)) <= 1 and 0 <= c - p <= 1 for o in nearest for c, p in nearest[o])
       and all(len(nearest[o]) == (1 if o % 2 else 3) for o in nearest),
       f"5 in orbit: {nearest[5]}; 60 in orbit: {nearest[60]}")


# ---------------------------------------------------------------- 3. planes
def planes(changes, follow_particles):
    g = nx.DiGraph()
    for _, a, b, go in changes:
        g.add_nodes_from([*a, *b])
        for k in a:
            for l in b:
                used_and_made = a[k] > b.get(k, 0) and b[l] > a.get(l, 0)
                if (l in go[k]) if follow_particles else used_and_made:
                    g.add_edge(k, l)
    c = nx.condensation(g)
    return c, [frozenset(c.nodes[n]["members"]) for n in nx.topological_sort(c)]


c, ps = planes(base + [COMPLETION], True)
cycles = [{"animal", "deluded"}, {"discerning", "deific"}, {"divine"}]
expected = [frozenset(k for k in kinds if not jeevans(k))] + \
           [frozenset(k for k in kinds if jeevans(k) and k.split()[1].rstrip(",") in s) for s in cycles]
report("3   Body and jeevan counted as two units, and particles followed: four planes in one line", ps == expected,
       "matter and bodies > second cycle > third cycle > last stage")
one = []
for pair, follow in ((True, False), (True, True), (False, False)):
    s, l = the_list(pair)
    one.append(len(planes(l + [COMPLETION], follow)[1]))
report("3b  If the pair is counted as one new kind, or only 'used up' and 'made' are looked at, all planes fall together",
       one == [1, 1, 1], f"planes found: {one}")


# ---------------------------------------------------------------- 4. nothing in a balance shows who opened a change
def random_body(kinds_n=5):
    """Changes that keep a random count of particles. Some go by themselves, the others wait."""
    w = [random.randint(1, 4) for _ in range(kinds_n)]
    changes = []
    while len(changes) < 7:
        a = [random.randint(0, 2) for _ in range(kinds_n)]
        b = [random.randint(0, 2) for _ in range(kinds_n)]
        if a != b and sum(a) and sum(i * j for i, j in zip(w, a)) == sum(i * j for i, j in zip(w, b)):
            changes.append((tuple(a), tuple(b)))
    return w, changes[:3], changes[3:]


def happen(x, ch):
    return tuple(i - j + k for i, j, k in zip(x, *ch)) if all(i >= j for i, j in zip(x, ch[0])) else None


ok = True
for _ in range(300):
    w, own, waiting = random_body()
    nq = 4
    receive = [[random.randrange(nq) for _ in range(3)] for _ in range(nq)]
    opens = [random.randrange(-1, len(waiting)) for _ in range(nq)]
    x, q, trace = tuple(random.randint(1, 5) for _ in w), 0, []
    first = x
    for _ in range(60):
        q = receive[q][x[0] % 3]                               # the body passes on a signal, jeevan takes it in
        if opens[q] >= 0 and (y := happen(x, waiting[opens[q]])):
            trace.append(waiting[opens[q]])
            x = y
        can = [c for c in own if happen(x, c)]
        if can:
            c = random.choice(can)
            trace.append(c)
            x = happen(x, c)
    y = first                                                  # the same course with jeevan struck out
    for c in trace:
        y = happen(y, c)
        ok &= y is not None and c in own + waiting and sum(i * j for i, j in zip(w, y)) == sum(i * j for i, j in zip(w, first))
    ok &= y == x
report("4   Strike out the signals and conditions, and a course of the body's own list is left, with every balance the same", ok, "300 random cases")

ok, courses = True, 0
for _ in range(40):
    w, own, waiting = random_body()
    x0 = tuple(random.randint(1, 4) for _ in w)
    level = {(): x0}
    for _ in range(3):                                         # every course of up to three waiting changes, or none
        level = {h + (u,): (x if u < 0 else happen(x, waiting[u])) for h, x in level.items() for u in range(-1, len(waiting))
                 if u < 0 or happen(x, waiting[u])}
        for h in level:
            courses += 1                                       # a jeevan that counts its rounds and opens h[0], h[1], ...
            q, x = 0, x0
            for _ in h:
                u = h[q]
                x = x if u < 0 else happen(x, waiting[u])
                q += 1
            ok &= x == level[h]
report("4b  Any course of the waiting changes can be opened by some jeevan, so the list by itself never shows which it was", ok, f"{courses:,} courses")


# ---------------------------------------------------------------- 5. what a body lets show
def told_apart(receive, opens, signals, acts):
    """Classes of conditions that this body can tell apart, by refining."""
    n = len(receive)
    label = [tuple(opens[q][u] for u in acts) for q in range(n)]
    while True:
        new = [(label[q],) + tuple(label[receive[q][s]] for s in signals) for q in range(n)]
        ids = {v: i for i, v in enumerate(sorted(set(new), key=repr))}
        new = [ids[v] for v in new]
        if len(set(new)) == len(set(label)):
            return new
        label = new


ok, fewer = True, 0
for _ in range(2000):
    n = 6
    receive = [[random.randrange(n) for _ in range(4)] for _ in range(n)]
    opens = [[random.choice((0, F(1, 2))) for _ in range(3)] for _ in range(n)]
    small = told_apart(receive, opens, range(2), range(1))
    large = told_apart(receive, opens, range(4), range(3))
    ok &= all(small[i] == small[j] for i in range(n) for j in range(n) if large[i] == large[j])
    fewer += len(set(small)) < len(set(large))
report("5   A body that passes on more and can do more never shows fewer conditions", ok, f"it shows more in {fewer} of 2,000 random cases")


# ---------------------------------------------------------------- 6. what could be found from outside
def chances(weights):
    s = sum(weights)
    return [F(w, s) for w in weights]


class Unit:
    """Body states 0..2, conditions 0..2, two signals, two acts. law[x][u] and opens[q] are lists of chances."""

    def __init__(self, sort):
        self.sort = sort
        self.signal = [random.randrange(2) for _ in range(3)]
        self.receive = [[random.randrange(3) for _ in range(2)] for _ in range(3)]
        self.law = [[chances([random.randint(1, 4) for _ in range(3)]) for _ in range(2)] for _ in range(3)]
        self.opens = [chances([random.randint(0, 3), random.randint(1, 3)]) for _ in range(3)]
        if sort == "no difference":
            if random.random() < 0.5:
                self.law = [[row[0], row[0]] for row in self.law]
            else:
                self.opens = [self.opens[0]] * 3
        if sort == "no receiving":
            self.receive = [[q, q] for q in range(3)]
        self.renew = chances([random.randint(1, 3) for _ in range(3)])

    def next_given(self, x, q):
        return tuple(sum(self.opens[q][u] * self.law[x][u][y] for u in range(2)) for y in range(3))

    def after(self, q, x):
        """Chances of the next condition when the body is in x."""
        if self.sort == "renewed":
            return {r: self.renew[r] for r in range(3)}
        return {self.receive[q][self.signal[x]]: F(1)}

    def past_matters(self, depth=5):
        """Do two courses of the body that end alike ever differ in the chances of what comes next?"""
        belief, seen = {(0,): self.after(0, 0)}, {}
        for _ in range(depth):
            new = {}
            for h, b in belief.items():
                x = h[-1]
                nxt = tuple(sum(b[q] * self.next_given(x, q)[y] for q in b) for y in range(3))
                if seen.setdefault(x, nxt) != nxt:
                    return True
                for y in range(3):
                    if nxt[y]:
                        post = {}
                        for q in b:
                            for r, p in self.after(q, y).items():
                                post[r] = post.get(r, 0) + b[q] * self.next_given(x, q)[y] / nxt[y] * p
                        new[h + (y,)] = {r: p for r, p in post.items() if p}
            belief = new
        return False

    def differs_somewhere(self):
        """Is there a state of the body that can go with two conditions giving different chances?"""
        q = self.receive[0][self.signal[0]]
        seen, todo = {(0, q)}, [(0, q)]
        while todo:
            x, q = todo.pop()
            for y in range(3):
                if self.next_given(x, q)[y]:
                    t = (y, self.receive[q][self.signal[y]])
                    if t not in seen:
                        seen.add(t)
                        todo.append(t)
        return any(self.next_given(x, q) != self.next_given(x, r) for x, q in seen for z, r in seen if x == z)


report("6   Without receiving, the present state of the body settles the chances, and the past adds nothing",
       all(not Unit("no receiving").past_matters() for _ in range(150)))
report("6b  The same holds if opening never alters the chances that the body's present state already fixes",
       all(not Unit("no difference").past_matters() for _ in range(150)))
units = [Unit("general") for _ in range(400)]
agree = [(u.differs_somewhere(), u.past_matters(9 if u.differs_somewhere() else 5)) for u in units]
report("6c  Otherwise two courses that end in the same state differ in what comes next, and only then",
       all(a == b for a, b in agree), f"{sum(a for a, _ in agree)} of 400 random units show it")
hidden = [Unit("renewed") for _ in range(150)]
report("6d  A condition that is drawn afresh each time looks like chance, although it does make a difference",
       all(not u.past_matters() for u in hidden) and any(len({u.next_given(0, q) for q in range(3)}) > 1 for u in hidden))


def written_in_body(u, depth=5):
    """The body carries a copy of the condition: are courses that end in the same state and copy ever different?"""
    seen, level = {}, [((0,), u.receive[0][u.signal[0]])]
    for _ in range(depth):
        new = []
        for h, q in level:
            nxt = u.next_given(h[-1], q)
            if seen.setdefault((h[-1], q), nxt) != nxt:
                return True
            new += [(h + (y,), u.receive[q][u.signal[y]]) for y in range(3) if nxt[y]]
        level = new
    return False


report("6e  If all that jeevan keeps is also written in the body, the past adds nothing beyond the body's present state",
       not any(written_in_body(u) for u in units[:100]))

# ---------------------------------------------------------------- 7. two fields
FIELDS = ["RR", "RT", "TR", "TT"]                              # field A, field B: rested or tired


def year(state, act):
    """'A' or 'B': sow that field. 'A+' or 'B+': first give back to that field, then sow it. A tired field that is sown is ruined."""
    s, i = list(state), "AB".index(act[0])
    if act.endswith("+"):
        s[i] = "R"
    if s[i] == "T":
        return None
    s[i], s[1 - i] = "T", "R"
    return "".join(s)


def largest(states, good_from):
    keep = set(states)
    while True:
        new = {s for s in keep if good_from(s, keep)}
        if new == keep:
            return keep
        keep = new


some = lambda acts: largest(FIELDS, lambda s, k: any(year(s, a) in k for a in acts))
every = lambda acts: largest(FIELDS, lambda s, k: all(year(s, a) in k for a in acts))
fixed = max(len(largest(FIELDS, lambda s, k: year(s, a) in k)) for a in "AB")
remembers = set()
for s0, last in itertools.product(FIELDS, "AB"):               # all it knows is which field was sown last
    s, prev, fine = s0, last, True
    for _ in range(20):
        act = "B" if prev == "A" else "A"
        s, prev = year(s, act), act
        if s is None:
            fine = False
            break
    truthful = s0 in ("RR", "TT") or s0["AB".index(last)] == "T"
    if fine and truthful:
        remembers.add(s0)
row = [len(every("AB")), fixed, len(remembers), len(some("AB")), len(some(["A", "B", "A+", "B+"]))]
report("7   Two fields, four situations: whatever comes, a fixed rule, remembering, seeing the soil, and giving back as well",
       row == [0, 0, 3, 3, 4], f"situations that can be kept: {row}")
receive = [[(q + 1) % 6] for q in range(6)]                    # six conditions that sow A, B, A, B, A, B
opens = [[q % 2 == 0, q % 2 == 1] for q in range(6)]
report("7b  Sowing the fields in turn takes two conditions, however many the machine was built with",
       len(set(told_apart(receive, opens, range(1), range(2)))) == 2, "six conditions reduce to two")


def random_game(n, acts):
    post = {(s, a): frozenset(random.sample(range(n), random.choice((1, 1, 2)))) for s in range(n) for a in range(acts)}
    return post, set(random.sample(range(n), random.randint(n // 2, n - 1)))


ok, up, down = True, 0, 0
for _ in range(1500):
    post, good = random_game(8, 4)
    best = lambda acts: largest(good, lambda s, k: any(post[s, a] <= k for a in acts))
    blind = lambda acts: largest(good, lambda s, k: all(post[s, a] <= k for a in acts))
    ch = [best(range(i)) for i in (1, 2, 3, 4)]
    bl = [blind(range(i)) for i in (1, 2, 3, 4)]
    ok &= all(a <= b for a, b in zip(ch, ch[1:])) and all(a >= b for a, b in zip(bl, bl[1:])) and bl[3] <= ch[0]
    up += len(ch[3]) > len(ch[0])
    down += len(bl[3]) < len(bl[0])
report("7c  More acts never shrink what can be kept by choosing, and never enlarge what is kept if any of them may be opened", ok,
       f"1,500 random cases; it grew in {up} and shrank in {down}")
ok, gain = True, 0
for _ in range(400):
    post, good = random_game(6, 3)
    fine_view = [random.randrange(4) for _ in range(6)]
    merge = [random.randrange(2) for _ in range(4)]
    coarse = [merge[v] for v in fine_view]
    under = lambda view, f: largest(good, lambda s, k: post[s, f[view[s]]] <= k)
    all_blind = largest(good, lambda s, k: all(post[s, a] <= k for a in range(3)))
    by_coarse = [under(coarse, f) for f in itertools.product(range(3), repeat=2)]
    by_fine = [under(fine_view, f) for f in itertools.product(range(3), repeat=4)]
    by_full = [under(list(range(6)), f) for f in itertools.product(range(3), repeat=6)]
    whole = largest(good, lambda s, k: any(post[s, a] <= k for a in range(3)))
    ok &= all(w in by_fine for w in by_coarse) and all(all_blind <= w for w in by_coarse + by_fine) and set().union(*by_full) == whole
    gain += max(map(len, by_fine)) > max(map(len, by_coarse))
report("7d  Whatever a rule keeps on a coarse view, a rule keeps on a finer one, and any rule keeps at least what blind opening keeps", ok,
       f"400 random cases; the finer view kept more in {gain}")
ok = True
for _ in range(2000):
    right = [[random.random() < 0.5 for _ in range(6)] for _ in range(4)]          # is act a right in situation s?
    fine_view = [random.randrange(4) for _ in range(6)]
    merge = [random.randrange(2) for _ in range(4)]
    settled = lambda view: {a for a in range(4) if all(right[a][s] == right[a][t] for s in range(6) for t in range(6) if view[s] == view[t])}
    ok &= settled([merge[v] for v in fine_view]) <= settled(fine_view)
report("7e  The acts whose rightness a view settles are still settled on a finer view", ok, "2,000 random cases")


# ---------------------------------------------------------------- 8. which lead is kept
def settle(followers, patience, chance_of_unchanging, steps, rng):
    """Follow a lead at least `patience` steps, then give it up at the first strain. Returns the last lead, and whether the unchanging one was ever given up."""
    every_so_often = {1: 1, 2: 7, 3: 40}                       # how often the changing leads change
    lead, taken_up, value, last_changes, dropped = 1, 0, ("x", 0), [], False
    for t in range(1, steps):
        strain = sum(1 for c in last_changes if c > t - 1 - followers)
        if t - 1 - taken_up >= patience and strain:
            dropped |= lead == 0
            lead = 0 if rng.random() < chance_of_unchanging else rng.choice((1, 2, 3))
            taken_up = t
        new = "same" if lead == 0 else (lead, t // every_so_often[lead])
        if new != value:
            last_changes = [c for c in last_changes if c > t - followers] + [t]
        value = new
    return lead, dropped


rng = random.Random(3)
ok = True
for followers in (4, 5):
    got = [settle(followers, followers, 0.1, 6000, rng) for _ in range(150)]
    ok &= all(lead == 0 and not dropped for lead, dropped in got)
report("8   With as much patience as there are followers, everyone who may try the unchanging lead ends with it and never gives it up", ok,
       "300 courses of 6,000 steps")
got = [settle(4, 3, 0.1, 6000, rng) for _ in range(150)]
report("8b  With one step less patience it is always given up again", all(dropped for _, dropped in got), "150 courses")
got = [settle(4, 4, 0.0, 6000, rng) for _ in range(150)]
report("8c  If it is never tried, the round of changing leads goes on", all(lead != 0 for lead, _ in got), "150 courses")

# ---------------------------------------------------------------- 9. understanding cannot be forced
ok, count = True, 0
for _ in range(1000):
    n = 6
    receive = [[random.randrange(n) for _ in range(3)] for _ in range(n)]
    goal = n - 1
    can = largest(range(n), lambda s, k: True)
    reach = {goal}
    while True:                                                # conditions from which some list of signals leads to the goal
        new = reach | {q for q in can if any(receive[q][s] in reach for s in range(3))}
        if new == reach:
            break
        reach = new
    force_single = {goal}
    force_choice = {goal}
    for _ in range(n):                                         # conditions from which the goal is reached whatever the learner does
        force_single |= {q for q in range(n) if any({receive[q][s]} <= force_single for s in range(3))}
        force_choice |= {q for q in range(n) if any({receive[q][s], q} <= force_choice for s in range(3))}
    ok &= force_single == reach and force_choice == {goal}
    count += len(reach) > 1
report("9   If signals settled the next condition, whatever they can bring about could be forced. If it is open to stay, nothing can.", ok,
       f"1,000 random cases, {count} of them with a way to the goal")

# ---------------------------------------------------------------- 10. the ten activities
TEN = {"mun": ("tasting", "selection"), "vritti": ("weighing", "analysis"), "chitta": ("contemplation", "picturing"),
       "buddhi": ("enlightenment", "resolve"), "atma": ("realisation", "authenticity")}
BEFORE = {"selection": F(1), "tasting": F(1), "analysis": F(1), "picturing": F(1), "weighing": F(1, 2)}
takes_in = sum(BEFORE.get(a, 0) for a, _ in TEN.values())
gives_out = sum(BEFORE.get(b, 0) for _, b in TEN.values())
report("10  Of the four and a half activities at work before awakening, one and a half take in and three give out",
       (takes_in, gives_out) == (F(3, 2), 3) and takes_in + gives_out == F(9, 2))
report("10b Of the five and a half still to awaken, three and a half take in and two give out",
       (5 - takes_in, 5 - gives_out) == (F(7, 2), 2))

# ---------------------------------------------------------------- 11. sizes
PROTON_J, NUCLEON_KG, EARTH_KG = 1.50327761802e-10, 1.6726e-27, 5.972e24
nucleons = EARTH_KG / NUCLEON_KG
report("11  The matter of the Earth would allow more than 10^49 completions, even at 61 particles each", nucleons / 61 > 1e49, f"{nucleons / 61:.1e}")
report("11b The weight of one proton stands for about 1.5e-10 joule, tens of thousands of million times the least cost of a yes-or-no decision",
       4e10 < PROTON_J / 3e-21 < 6e10, f"{PROTON_J / 3e-21:.1e}")

print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
sys.exit(0 if all(RESULTS) else 1)
