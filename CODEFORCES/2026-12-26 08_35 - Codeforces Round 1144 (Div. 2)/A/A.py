from sys import stdin

MULTI_TEST = True


def readLine():
    return stdin.readline().strip()


def readInt():
    return int(readLine())


def readInts():
    return list(map(int, readLine().split()))


def solve():
    n = readInt()
    s = readLine()
    merge = 0

    i = 0
    while i < n:
        if s[i] == 'R':
            merge += 1
            i += 1
        i += 1
    
    ans = n - merge
    print(ans)

def main():
    t = readInt()

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
