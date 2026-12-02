"""
Unit 3 Individual Project - Greedy media-file-to-disk transfer.

Greedy strategy: Best-Fit Decreasing (BFD) with a final "downsize" pass.
  1. Sort files largest -> smallest.
  2. Put each file on the OPEN disk whose remaining space is smallest but
     still big enough (best fit). If no open disk fits, open the largest
     unused disk that can hold the file.
  3. Downsize: move each used disk's contents to the smallest unused disk
     that can still hold them, so less space is left unused.
Returns map[i] = 0-based index of the disk that file i goes on (-1 = no disk can hold it).
"""
from itertools import product


def greedy_transfer(n, s, m, t):
    file_order = sorted(range(n), key=lambda i: s[i], reverse=True)   # O(n log n)
    unused = sorted(range(m), key=lambda j: t[j], reverse=True)       # O(m log m)
    remaining = [t[j] for j in range(m)]
    open_disks = []
    files_on = {j: [] for j in range(m)}
    disk_map = [-1] * n

    for i in file_order:                                  # n files
        best = -1
        for j in open_disks:                              # up to m open disks
            if remaining[j] >= s[i] and (best == -1 or remaining[j] < remaining[best]):
                best = j
        if best == -1:                                    # open a new disk
            if unused and t[unused[0]] >= s[i]:
                best = unused.pop(0)
                open_disks.append(best)
            else:
                continue                                  # file fits on no disk
        disk_map[i] = best
        remaining[best] -= s[i]
        files_on[best].append(i)

    # Downsize pass: biggest loads pick first, each takes the tightest unused disk.
    for j in sorted(open_disks, key=lambda d: t[d] - remaining[d], reverse=True):
        load = t[j] - remaining[j]
        candidates = [k for k in unused if load <= t[k] < t[j]]
        if candidates:
            k = min(candidates, key=lambda d: t[d])
            unused.remove(k)
            unused.append(j)
            for i in files_on[j]:
                disk_map[i] = k
            files_on[k], files_on[j] = files_on[j], []
            remaining[k], remaining[j] = t[k] - load, t[j]
    return disk_map


def evaluate(s, t, disk_map):
    """Return (disks used, total unused MB on used disks, files not placed)."""
    load = {}
    for i, d in enumerate(disk_map):
        if d >= 0:
            load[d] = load.get(d, 0) + s[i]
    assert all(load[d] <= t[d] for d in load), "capacity exceeded"
    return len(load), sum(t[d] - load[d] for d in load), disk_map.count(-1)


def brute_force(n, s, m, t):
    """Try all m^n assignments; keep the best feasible one. O(m^n * (n + m))."""
    best, best_map = None, None
    for assign in product(range(m), repeat=n):
        load = [0] * m
        for i, d in enumerate(assign):
            load[d] += s[i]
        if any(load[d] > t[d] for d in range(m)):
            continue
        used = [d for d in range(m) if load[d] > 0]
        score = (sum(t[d] - load[d] for d in used), len(used))
        if best is None or score < best:
            best, best_map = score, list(assign)
    return best_map


if __name__ == "__main__":
    import random, time

    print("Example 1 - company scenario")
    s = [700, 450, 300, 250, 200, 150, 100, 50]
    t = [1000, 500, 1000, 2000, 750]
    mp = greedy_transfer(len(s), s, len(t), t)
    print("  map =", mp, " (disks used, unused MB, unplaced) =", evaluate(s, t, mp))

    print("Example 2 - greedy is NOT optimal (6 files, three 10 MB disks)")
    s = [5, 4, 3, 3, 3, 2]; t = [10, 10, 10]
    g = greedy_transfer(6, s, 3, t); b = brute_force(6, s, 3, t)
    print("  greedy:", g, evaluate(s, t, g))
    print("  brute :", b, evaluate(s, t, b))

    print("Random comparison vs brute force (n=7, m=4, 300 trials)")
    random.seed(3)
    opt = tried = 0
    for _ in range(300):
        s = [random.randint(1, 60) for _ in range(7)]
        t = [random.randint(60, 140) for _ in range(4)]
        if sum(s) > sum(t):
            continue
        g = evaluate(s, t, greedy_transfer(7, s, 4, t))
        bm = brute_force(7, s, 4, t)
        if bm is None or g[2]:
            continue
        b = evaluate(s, t, bm)
        tried += 1
        opt += (g[:2] == b[:2])
    print(f"  greedy matched the optimum in {opt} of {tried} solvable cases")

    print("Running time growth")
    for n in (6, 7, 8, 9):
        s = [random.randint(1, 50) for _ in range(n)]; t = [100] * 4
        t0 = time.perf_counter(); greedy_transfer(n, s, 4, t); g = time.perf_counter() - t0
        t0 = time.perf_counter(); brute_force(n, s, 4, t); bt = time.perf_counter() - t0
        print(f"  n={n}, m=4: greedy {g*1e6:7.1f} us   brute force {bt*1e3:8.1f} ms ({4**n} assignments)")
