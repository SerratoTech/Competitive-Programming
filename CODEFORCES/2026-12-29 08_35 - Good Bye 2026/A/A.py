from sys import stdin

MULTI_TEST = True

def readLine():
    return stdin.readline().strip()

def readInt():
    return int(readLine())

def readInts():
    return list(map(int, readLine().split()))

def solve() -> int:
    n = readInt()
    a = readInts()

    if n <= 1:
        return 0

    s = set(a)

    for i in range(n - 2, -1, -1):
        for j in range(0, i + 1):
            if a[i] + a[j] in s:
                s.remove(a[i] + a[j])

    return n - len(s)

def main():
    t = readInt() if MULTI_TEST else 1

    for _ in range(t):
        ans = solve()
        print(ans)

if __name__ == "__main__":
    main()
