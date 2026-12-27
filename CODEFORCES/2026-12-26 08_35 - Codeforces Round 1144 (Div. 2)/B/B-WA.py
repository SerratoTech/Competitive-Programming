from configparser import MissingSectionHeaderError
from re import M
from sys import stdin

MULTI_TEST = True


def readLine():
    return stdin.readline().strip()


def readInt():
    return int(readLine())


def readInts():
    return list(map(int, readLine().split()))


def odds(n: int) -> int:
    return (n + 1) // 2


def evens(n: int) -> int:
    return n // 2


def calc_1(t: int, l1: int, l2: int):
    return odds(t) * (l1 + 1) - (evens(t) * l2)


def calc_2(t: int, l2: int, l1: int):
    return evens(t) * (l2 + 1) - (odds(t) * l1)


def calc(r: int, a: int, b: int) -> int:
    return r * (a + 1 - b)


def lower_bound(n: int, a: int, b: int):
    l, r = 0, n
    while l <= r:
        mid = (l + r) // 2
        f = calc(mid, a, b)
        # print(f"B1 - {l=} {r=} {mid=} {a=} {b=} {n=} {f=} {(n - f)=}")

        if f == n:
            return mid
        elif f > n:
            r = mid - 1
        else:
            l = mid + 1
    # print(f"B1 - {l=} {r=} {mid=} {a=} {b=} {n=} {f=} {(n - f)=}")
    # print()

    mid = (l + r) // 2
    f = calc(mid, a, b)

    if f == n:
        return mid
    elif f > n:
        return mid - 1
    else:
        return mid + 1


def solve():
    n, m, l1, r1, l2, r2 = readInts()

    # n = [(l1 + 1) * x] + k, where x >= 0, k >= 0
    # n - k = [(l1 + 1) * x]
    # (n - k) / (l1 + 1) = x
    # x1 = n // (l1 + 1)
    # x2 = m // (l2 + 1)

    """
    4 2 2 4 2 5
    1 4 - t: 1
    3 1 - t: 2
    0 3 - t: 3
    2 0 - t: 4

    p = l1 + 1 - l2
    q = l2 + 1 - l1

    l1 - l2 < l2 - l1
    """

    if l1 > l2:
        # print("FIRST")
        x = lower_bound(n, l1, l2)
    else:
        # print("SECOND")
        x = lower_bound(m, l2, l1)
    # print(f"{x=}")

    fish_caps = n - calc(x, l1, l2)
    cat_caps = m - calc(x, l2, l1)
    winner = 0

    while fish_caps >= 0 and cat_caps >= 0:
        fish_caps -= (l1 + 1)

        if fish_caps < 0:
            winner = 1
            break

        cat_caps += l1

        cat_caps -= (l2 + 1)

        if cat_caps < 0:
            winner = 0
            break

        fish_caps += l2
        x += 1
    # print(f"{fish_caps=} {cat_caps=}")

    ans = "Fish" if winner == 0 else "Cat"
    print(ans)


def main():
    t = readInt()

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
