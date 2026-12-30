from sys import stdin

MULTI_TEST = True

def readLine():
    return stdin.readline().strip()

def readInt():
    return int(readLine())

def readInts():
    return list(map(int, readLine().split()))

def is_border(x, y, n, m) -> bool:
    return x == 1 or x == n or y == 1 or y == m

def solve() -> int:
    n, m = readInts()
    x, y = readInts()

    if is_border(x, y, n, m):
        return 0

    result = (n * m) - 9

    return 1 if result % 2 == 0 else 0

def main():
    t = readInt() if MULTI_TEST else 1

    for _ in range(t):
        winner = solve()
        print('Alice' if winner == 0 else 'Bob')

if __name__ == "__main__":
    main()
