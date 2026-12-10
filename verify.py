"""Count inputs once even if they admit multiple repairs."""
from functools import cache
from itertools import product
from math import comb


def count(k):
    words = list(product(range(2), repeat=k))

    @cache
    def expand(u, marked, used, w):
        result = []
        for j in range(-1, 0 if used else k):
            v = w if j < 0 else w[:j] + (w[j]+1,) + w[j+1:]
            if v < u:
                continue
            s = marked
            for i in range(k-1):
                if v[i] > v[i+1] and not (marked >> i & 1):
                    break
                if v[i] < v[i+1]:
                    s |= 1 << i
            else:
                result.append((v, s, used or j >= 0))
        return result

    states = [frozenset([((), 0, False)])]
    index = {states[0]: 0}
    graph = []
    for state in states:
        row = []
        for w in words:
            nxt = frozenset(t for u, s, used in state for t in expand(u, s, used, w))
            if not nxt:
                continue
            if nxt not in index:
                index[nxt] = len(states)
                states.append(nxt)
            row.append(index[nxt])
        graph.append(row)
    expand.cache_clear()
    v = [1]*len(graph)
    a = [1]
    d = 2**k + 1
    for _ in range(2*d-1):
        v = [sum(v[j] for j in row) for row in graph]
        a.append(v[0])
    for m in range(d+1, 2*d):
        assert sum((-1)**j * comb(d, j) * a[m-j] for j in range(d+1)) == 0
    assert sum((-1)**j * comb(d-1, j) * a[-1-j] for j in range(d)) == k*2**(k-1)
    return len(graph), sum(map(len, graph)), a[1:4]


def brute(allow_two):
    def good(flat):
        rows = [flat[i:i+3] for i in range(0, 9, 3)]
        cols = list(zip(*rows))
        return rows == sorted(rows) and cols == sorted(cols)
    return sum(good(a) or any(good(a[:j]+(a[j]+1,)+a[j+1:])
                              for j in range(9) if allow_two or not a[j])
               for a in product((0, 1), repeat=9))


if __name__ == '__main__':
    assert brute(True) == 145 and brute(False) == 143
    expected = [(5, 9, [2, 4, 7]), (19, 54, [4, 12, 33]),
                (76, 353, [7, 33, 145]), (316, 2603, [11, 78, 545]),
                (1340, 20866, [16, 162, 1770]), (5736, 174597, [22, 304, 5052])]
    for k, row in enumerate(expected, 1):
        assert count(k) == row
        print('A225900 OK', k, row)
