#!/usr/bin/env python3
# Competitive Programming | Python 3 / PyPy 3
# Codeforces-oriented master template.
# Uncomment only the optional imports and reference blocks you need.
# Reference blocks use ordinary line comments so editors can toggle them safely.
#
# Example blocks use problem-dependent placeholder names; they are not
# intended to be uncommented all at once.
# Reference sections are arranged from specialized to everyday usage.

from sys import stdin

# =============================================================================
# OPTIONAL STANDARD LIBRARY IMPORTS
# =============================================================================

# from array import array
# from random import randint
# from operator import itemgetter, xor
# from functools import lru_cache, reduce
# from itertools import accumulate, combinations, permutations, product, islice
# from math import gcd, lcm, isqrt, ceil, floor, comb, factorial, inf
# from heapq import heapify, heappush, heappop, heappushpop, heapreplace
# from bisect import bisect_left, bisect_right
# from collections import Counter, defaultdict, deque, OrderedDict
# from sys import stdout, stderr, setrecursionlimit

# =============================================================================
# OPTIONAL CONSTANTS
# =============================================================================

# setrecursionlimit(200_000)  # ONLY if needed; prefer iterative traversal.
# MAXN = 10**6
# EPS = 1e-9
# DIR4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
# DIR8 = DIR4 + ((1, 1), (1, -1), (-1, 1), (-1, -1))
# INF = 10**30          # Choose a value strictly larger than possible answers.
# MOD = 998244353
# MOD = 10**9 + 7       # Use the modulus specified in the problem.

# =============================================================================
# SPECIALIZED REFERENCES (COMMENTED OUT)
# =============================================================================

# === Compact storage / local randomized stress tests =======================
# Requires: array and randint respectively.
#
# compact = array("q", [0]) * n  # Signed 64-bit values; unlike int, can overflow.
# flags = bytearray(n)           # Compact byte flags, initially all zero.
#
# for _ in range(1000):
#     n = randint(1, 10)
#     a = [randint(-10, 10) for _ in range(n)]
#     assert my_solution(a) == brute_force(a)
# # For local use only; remove stress tests before submitting.

# === Alternative: bulk numeric input (non-interactive only) =================
# Replace main()/solve() parsing with this approach; never mix it with text input.
# Requires: islice from itertools, stdout from sys.
#
# def main():
#     tokens = map(int, stdin.buffer.read().split())
#     t = next(tokens)
#     out = []
#     for _ in range(t):
#         n = next(tokens)
#         a = list(islice(tokens, n))
#         out.append(str(sum(a)))  # Replace with the real solution.
#     if out:
#         stdout.write("\n".join(out) + "\n")

# === Alternative: binary line-based input ===================================
# Use this variant INSTEAD OF the active text input functions; do not mix them.
# Numeric parsing avoids decoding; byte indexing returns integers.
#
# readline = stdin.buffer.readline
#
# def readBytes():
#     return readline().rstrip(b"\r\n")
#
# def readLine():
#     return readline().decode().rstrip("\r\n")
#
# def readInt():
#     return int(readline())
#
# def readInts():
#     return list(map(int, readline().split()))
#
# s = readBytes()                 # Compare with b"abc", not "abc".
# grid = [readBytes() for _ in range(n)]
# n, m = map(int, readline().split())

# === Iterative segment tree: O(n) build, O(log n) set/query ==================
# op must be associative; identity must be neutral for op.
# BEGIN SegmentTree
# class SegmentTree:
#     def __init__(self, values, op, identity):
#         self.op = op
#         self.identity = identity
#         self.size = 1
#         while self.size < len(values):
#             self.size <<= 1
#         self.tree = [identity] * (2 * self.size)
#         self.tree[self.size:self.size + len(values)] = values
#         for i in range(self.size - 1, 0, -1):
#             self.tree[i] = op(self.tree[i << 1], self.tree[i << 1 | 1])
#
#     def set(self, i, value):
#         i += self.size
#         self.tree[i] = value
#         while i > 1:
#             i >>= 1
#             self.tree[i] = self.op(
#                 self.tree[i << 1], self.tree[i << 1 | 1]
#             )
#
#     def query(self, l, r):
#         left = right = self.identity
#         l += self.size
#         r += self.size
#         while l < r:
#             if l & 1:
#                 left = self.op(left, self.tree[l])
#                 l += 1
#             if r & 1:
#                 r -= 1
#                 right = self.op(self.tree[r], right)
#             l >>= 1
#             r >>= 1
#         return self.op(left, right)
# END SegmentTree
#
# Usage:
# seg = SegmentTree(a, min, float("inf"))
# seg.set(i, x)
# answer = seg.query(l, r)         # Half-open [l, r).

# === Fenwick tree: O(log n) point addition and range sum =====================
# External indexes are zero-based; queries use half-open ranges [l, r).
# BEGIN Fenwick
# class Fenwick:
#     def __init__(self, n):
#         self.n = n
#         self.tree = [0] * (n + 1)
#
#     def add(self, i, delta):
#         i += 1
#         while i <= self.n:
#             self.tree[i] += delta
#             i += i & -i
#
#     def prefix(self, r):
#         ans = 0
#         while r > 0:
#             ans += self.tree[r]
#             r -= r & -r
#         return ans
#
#     def query(self, l, r):
#         return self.prefix(r) - self.prefix(l)
# END Fenwick
#
# Usage: fw = Fenwick(n); fw.add(i, delta); ans = fw.query(l, r).
# Valid updates: 0 <= i < n. Valid queries: 0 <= l <= r <= n.

# === 0/1 knapsack: O(n * capacity), O(capacity) extra memory =================
# Nonnegative weights, maximize value with total weight <= capacity.
# BEGIN knapsack
# def knapsack(items, capacity):
#     dp = [0] * (capacity + 1)
#     for weight, value in items:
#         for w in range(capacity, weight - 1, -1):
#             dp[w] = max(dp[w], dp[w - weight] + value)
#     return dp[capacity]
# END knapsack

# === Trial division: O(sqrt(n)), n >= 1 ======================================
# BEGIN factorize
# def factorize(n):
#     factors = {}
#     p = 2
#     while p * p <= n:
#         while n % p == 0:
#             factors[p] = factors.get(p, 0) + 1
#             n //= p
#         p = 3 if p == 2 else p + 2
#     if n > 1:
#         factors[n] = 1
#     return factors
# END factorize

# === Sieve of Eratosthenes: O(n log log n), n >= 0 ===========================
# Requires: isqrt.
# BEGIN sieve
# def sieve(n):
#     prime = bytearray(b"\x01") * (n + 1)
#     prime[0] = 0
#     if n >= 1:
#         prime[1] = 0
#     for p in range(2, isqrt(n) + 1):
#         if prime[p]:
#             start = p * p
#             prime[start:n + 1:p] = bytes((n - start) // p + 1)
#     return prime
# END sieve

# === Longest strictly increasing subsequence: O(n log n) ====================
# Requires: bisect_left. For nondecreasing subsequences, use bisect_right.
# BEGIN lis_length
# def lis_length(a):
#     tails = []
#     for x in a:
#         i = bisect_left(tails, x)
#         if i == len(tails):
#             tails.append(x)
#         else:
#             tails[i] = x
#     return len(tails)
# END lis_length

# === Combinatorics / iterators ==============================================
# Requires: combinations, permutations, product.
#
# for pair in combinations(a, 2):
#     pass
# for p in permutations(a):
#     pass
# for x, y in product(range(n), range(m)):
#     pass
# first_k = list(islice(iter(a), k))

# === Memoization, sorting keys, reductions =================================
# Requires: lru_cache, reduce, itemgetter, xor as needed.
#
# pairs.sort(key=itemgetter(1))   # Sort by second component.
# xor_all = reduce(xor, a, 0)
#
# @lru_cache(maxsize=None)
# def fib(n):
#     if n < 2:
#         return n
#     return fib(n - 1) + fib(n - 2)
#
# # For a new test case, call fib.cache_clear() if cached state is case-specific.
# # Deep recursion may still hit interpreter stack or memory limits.

# =============================================================================
# COMMON ALGORITHMS AND DATA STRUCTURES (COMMENTED OUT)
# =============================================================================

# Uncomment the code inside the BEGIN/END block and required imports.
# Unless specified otherwise, nodes and indexes are zero-based.

# === Kahn topological sort: O(V + E), None for cyclic graphs =================
# Requires: deque.
# BEGIN topological_sort
# def topological_sort(adj):
#     n = len(adj)
#     indegree = [0] * n
#     for neighbors in adj:
#         for v in neighbors:
#             indegree[v] += 1
#     q = deque(u for u in range(n) if indegree[u] == 0)
#     order = []
#     while q:
#         u = q.popleft()
#         order.append(u)
#         for v in adj[u]:
#             indegree[v] -= 1
#             if indegree[v] == 0:
#                 q.append(v)
#     return order if len(order) == n else None
# END topological_sort

# === Dijkstra: O((V + E) log(V + E)), nonnegative weights ====================
# Requires: heappush, heappop. adj[u] contains (v, weight).
# BEGIN dijkstra
# def dijkstra(adj, source):
#     dist = [float("inf")] * len(adj)
#     dist[source] = 0
#     pq = [(0, source)]
#     while pq:
#         d, u = heappop(pq)
#         if d != dist[u]:
#             continue
#         for v, w in adj[u]:
#             nd = d + w
#             if nd < dist[v]:
#                 dist[v] = nd
#                 heappush(pq, (nd, v))
#     return dist
# END dijkstra

# === Disjoint Set Union: amortized O(alpha(n)) ==============================
# Path compression + union by size. parent[root] stores negative size.
# BEGIN DSU
# class DSU:
#     def __init__(self, n):
#         self.parent = [-1] * n
#         self.components = n
#
#     def find(self, x):
#         p = self.parent
#         while p[x] >= 0:
#             if p[p[x]] >= 0:
#                 p[x] = p[p[x]]
#             x = p[x]
#         return x
#
#     def union(self, a, b):
#         a, b = self.find(a), self.find(b)
#         if a == b:
#             return False
#         if self.parent[a] > self.parent[b]:
#             a, b = b, a
#         self.parent[a] += self.parent[b]
#         self.parent[b] = a
#         self.components -= 1
#         return True
#
#     def same(self, a, b):
#         return self.find(a) == self.find(b)
#
#     def size(self, x):
#         return -self.parent[self.find(x)]
# END DSU

# === Binary search on a monotone predicate: O(log(hi - lo)) ==================
# Returns first true integer in [lo, hi), or hi if none is true.
# BEGIN first_true
# def first_true(lo, hi, ok):
#     while lo < hi:
#         mid = (lo + hi) // 2
#         if ok(mid):
#             hi = mid
#         else:
#             lo = mid + 1
#     return lo
# END first_true

# === Iterative DFS: O(V + E), reachability ===================================
# BEGIN dfs
# def dfs(adj, source):
#     seen = [False] * len(adj)
#     seen[source] = True
#     stack = [source]
#     order = []
#     while stack:
#         u = stack.pop()
#         order.append(u)
#         for v in adj[u]:
#             if not seen[v]:
#                 seen[v] = True
#                 stack.append(v)
#     return order
# END dfs

# === BFS: O(V + E), shortest distances in an unweighted graph ===============
# Requires: deque. Unreachable nodes have distance -1.
# BEGIN bfs
# def bfs(adj, source):
#     dist = [-1] * len(adj)
#     dist[source] = 0
#     q = deque([source])
#     while q:
#         u = q.popleft()
#         for v in adj[u]:
#             if dist[v] == -1:
#                 dist[v] = dist[u] + 1
#                 q.append(v)
#     return dist
# END bfs

# === Unweighted / weighted graph construction =============================
#
# n, m = readInts()
# adj = [[] for _ in range(n)]
# for _ in range(m):
#     u, v = readInts0()
#     adj[u].append(v)
#     adj[v].append(u)            # Remove for a directed graph.
#
# adj = [[] for _ in range(n)]
# for _ in range(m):
#     u, v, w = readInts()
#     u -= 1
#     v -= 1
#     adj[u].append((v, w))
#     adj[v].append((u, w))       # Remove for a directed graph.

# =============================================================================
# EVERYDAY PYTHON REFERENCE (COMMENTED OUT)
# =============================================================================

# === Bit manipulation ======================================================
#
# mask |= 1 << i                  # Set bit.
# mask &= ~(1 << i)               # Clear bit.
# mask ^= 1 << i                  # Toggle bit.
# bit = (mask >> i) & 1
# lowest = mask & -mask
# bits = mask.bit_count()         # Python >= 3.10.
# for mask in range(1 << n):
#     pass
# sub = mask
# while sub:
#     # Process each nonzero submask.
#     sub = (sub - 1) & mask

# === Mathematics ===========================================================
# Requires: gcd, lcm, isqrt, comb as needed.
#
# g = gcd(a, b)
# l = lcm(a, b)
# root = isqrt(n)                 # Exact integer square root, n >= 0.
# ceil_div = -(-a // b)           # Integer ceiling division, b > 0.
# c = comb(n, k)
# f = factorial(n)
# up, down = ceil(x), floor(x)   # Avoid floating-point rounding for integers.
# power = pow(a, exponent, mod)   # Modular exponentiation.
# inverse = pow(a, -1, mod)       # When gcd(a, mod) == 1 (Python >= 3.8).
# # For a prime mod, inverse = pow(a, mod - 2, mod), provided a % mod != 0.

# === Prefix sums / coordinate compression ===================================
# Requires: accumulate for the first example.
#
# prefix = list(accumulate(a, initial=0))
# range_sum = prefix[r] - prefix[l]  # Half-open [l, r).
# values = sorted(set(a))
# rank = {v: i for i, v in enumerate(values)}
# compressed = [rank[v] for v in a]

# === Priority queue (min-heap / portable max-heap) ===========================
# Requires: heapify, heappush, heappop.
#
# pq = [(3, "c"), (1, "a"), (2, "b")]
# heapify(pq)                     # O(n).
# heappush(pq, (0, "z"))
# priority, value = heappop(pq)   # Smallest tuple first, O(log n).
# removed = heappushpop(pq, (5, "e"))  # Requires heappushpop.
# removed = heapreplace(pq, (6, "f"))  # Requires heapreplace; heap nonempty.
#
# pq = []
# heappush(pq, -10)
# heappush(pq, -20)
# maximum = -heappop(pq)          # 20; compatible with older PyPy versions.

# === Queue, deque, stack ===================================================
# Requires: deque.
#
# q = deque([source])
# q.append(v)
# q.appendleft(v)
# u = q.popleft()                 # FIFO, O(1).
# last = q.pop()
# q.extend([1, 2, 3])
# stack = []
# stack.append(v)
# u = stack.pop()                 # LIFO.

# === Binary search / lower_bound / upper_bound =============================
# Requires: bisect_left, bisect_right. Array must be sorted.
#
# a = [1, 2, 2, 4, 7]
# left = bisect_left(a, 2)        # First index with a[i] >= 2: 1.
# right = bisect_right(a, 2)      # First index with a[i] > 2: 3.
# exists = left < len(a) and a[left] == 2
# count = right - left
# count_in_range = bisect_right(a, hi) - bisect_left(a, lo)
# # Inserting into a list is O(n), not O(log n).

# === Sets, dictionaries, frequency tables ==================================
#
# s = set()
# s.add(x)
# s.discard(x)                    # No exception if absent.
# exists = x in s
# d = {}
# d[x] = d.get(x, 0) + 1
# value = d.pop(x, None)
# cnt = Counter(a)                # Requires Counter.
# most_common = cnt.most_common(k)
# groups = defaultdict(list)      # Requires defaultdict.
# groups[key].append(x)
# recent = OrderedDict()         # Requires OrderedDict.
# recent[x] = value
# recent.move_to_end(x)
# oldest_key, oldest_value = recent.popitem(last=False)
# # dict and set are hash-based; they are NOT ordered-tree map/set.

# === Lists, matrices, tuples, sorting ======================================
#
# a = [0] * n
# matrix = [[0] * m for _ in range(n)]  # Never [[0] * m] * n.
# pairs = [(3, 2), (1, 5), (3, 1)]
# pairs.sort()                    # Lexicographic order.
# pairs.sort(key=lambda p: (p[0], -p[1]))
# a.sort(reverse=True)
# a.append(x)
# x = a.pop()                     # Stack: O(1) amortized.
# for i, x in enumerate(a):
#     pass
# for i in range(n - 1, -1, -1):
#     pass
# for x, y in zip(a, b):
#     pass

# === Debugging (optional) ===================================================
# Requires: stderr from sys. Keep DEBUG disabled when submitting.
#
# DEBUG = False
#
# def dd(*values):
#     if DEBUG:
#         print(*values, file=stderr)
#
# dd("n:", n, "a:", a)

# === Additional input helpers (optional) ===================================
#
# def readFloat():
#     return float(readLine())
#
# def readFloats():
#     return list(map(float, readLine().split()))
#
# def readInts0():
#     return [x - 1 for x in readInts()]
#
# Use readInts0() only when EVERY value represents a one-based index.

# === Common input/output examples ===========================================
# Each input call consumes one line.
#
# Interactive problems: read incrementally and flush each query.
# print("?", x, flush=True)
# response = readInt()
#
# Batched output requires stdout from sys.
# out = []
# out.append(str(answer))
# if out:
#     stdout.write("\n".join(out) + "\n")
#
# n = readInt()
# n, m = readInts()
# a = readInts()                 # Mutable list of integers.
# u, v = readInts0()              # One-based indices -> zero-based.
# x, y = map(int, readLine().split())
# s = readLine()                  # str; removes surrounding whitespace.
# c = readFloat()
# values = readFloats()
# a = [readInts() for _ in range(n)]
# grid = [readLine() for _ in range(n)]
#
# print(*a)
# print(*a, sep="\n")
# print("YES" if condition else "NO")
# print(f"{answer:.10f}")

# =============================================================================
# SOLUTION
# =============================================================================

# Set False for problems with a single test case and no leading test count.
MULTI_TEST = True


def readLine():
    return stdin.readline().strip()


def readInt():
    return int(readLine())


def readInts():
    return list(map(int, readLine().split()))


def solve():
    n = readInt()
    print(n)


def main():
    t = readInt() if MULTI_TEST else 1

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
