"""Check the five-cycle calculation with Python 3.9 or later."""
from functools import lru_cache
from itertools import combinations, product

TURNS = frozenset(range(1, 14))


@lru_cache(None)
def defect(own, target):
    """Exact arc defect, Theorem 2.1 of arXiv:2612.02800v1, p. 4."""
    kept = target[:-1]
    total = sum(14-t for t in kept) - sum(14-t for t in own)
    # At a third-party turn t the gain is the largest nonnegative
    # partial sum of the arc weights strictly to the right of t.
    gain = 0
    for t in range(13, 0, -1):
        if t in own:
            gain = max(0, gain-1)
        elif t in kept:
            gain += 1
        elif t not in target:
            total += gain
    return total


def compatible(a, b):
    return defect(a, b) <= 0 and defect(b, a) <= 0


def count(sizes, prefix=(), free=TURNS):
    """Assign each vertex its sorted turns, testing each completed edge."""
    if len(prefix) == 5:
        return int(compatible(prefix[-1], prefix[0]))
    total = 0
    for block in combinations(sorted(free), sizes[len(prefix)]):
        if not prefix or compatible(prefix[-1], block):
            total += count(sizes, prefix+(block,), free.difference(block))
    return total


def allowed(s):
    # Count gap, Corollary 6.2(a) of arXiv:2611.41596v1, p. 10.
    return all(min(a,b) > 2 or abs(a-b) <= 1
               for a,b in zip(s, s[1:]+s[:1]))


def margin(word, observer, block):
    """Sincere draft with one modified ranking. Goods are numbered best first."""
    base = tuple(range(13))
    moved = block + tuple(g for g in base if g not in block)
    rankings = [moved if i == observer else base for i in range(5)]
    free = set(base)
    bundles = [[] for _ in rankings]
    for i in word:
        g = next(g for g in rankings[i] if g in free)
        free.remove(g)
        bundles[i].append(g)
    worst = -100
    for i, ranking in enumerate(rankings):
        own = sum(13-ranking.index(g) for g in bundles[i])
        for j in ((i-1)%5, (i+1)%5):
            values = [13-ranking.index(g) for g in bundles[j]]
            worst = max(worst, sum(values)-min(values)-own)
    return worst


def check_promotions():
    word = tuple(int(s)-1 for s in "1124234355535")
    counts = []
    for k in range(6):
        defects = [margin(word, i, b) for i in range(5)
                   for b in combinations(range(13), k)]
        counts.append(len(defects))
        print("Promoted goods, cases, largest difference:", k, len(defects), max(defects))
        assert (max(defects) > 0) == (k == 5)
    assert sum(counts[:5]) == 5465


if __name__ == "__main__":
    sizes = [s for s in product(range(14), repeat=5) if sum(s)==13 and allowed(s)]
    assert len(sizes)==10 and all(sorted(s)==[2,2,3,3,3] for s in sizes)
    universal = sum(map(count, sizes))
    print("Size vectors after the count gap:", len(sizes))
    print("Universal words:", universal)
    assert universal == 0
    w = "3541235211244"
    sets = [tuple(t for t,c in enumerate(w,1) if c==v) for v in "12345"]
    arcs = [(defect(a,b),defect(b,a)) for a,b in zip(sets,sets[1:]+sets[:1])]
    print("Forward and reverse defects on 12, 23, 34, 45, 51:", arcs)
    assert max(map(max, arcs)) == 1
    check_promotions()
