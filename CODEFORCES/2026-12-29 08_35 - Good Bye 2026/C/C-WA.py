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

def calc_or_sum(a: list[int]) -> int:
    n = len(a)
    
    if n == 0:
        return 0

    or_sum = a[0]

    for i in range(1, n):
        or_sum = or_sum | a[i]
    
    return or_sum

def calc_and_sum(a: list[int]) -> int:
    n = len(a)
    
    if n == 0:
        return 0

    and_sum = a[0]

    for i in range(1, n):
        and_sum = and_sum & a[i]

    return and_sum

def solve() -> int:
    n, k = readInts()
    a = readInts()
    
    or_sum = calc_or_sum(a)
    or_sum_bits = format(or_sum, 'b')
    max_bits = len(or_sum_bits)

    print()
    print(f"{n=} {k=}")
    print(f"{a=}")
    print(f"{or_sum_bits=}")
    print(f"{max_bits=}")

    sorted_bits = []

    for ai in a:
        ai_bits = f"{ai:0{max_bits}b}"
        sorted_bits.append((ai, ai_bits))
        print((ai, ai_bits), end=' ')
    print()

    sorted_bits.sort(key=lambda x: x[1])
    sorted_bits.reverse()
    b = [x[0] for x in sorted_bits]

    or_sum = calc_or_sum(b[:k])
    and_sum = calc_and_sum(b[:k])
    
    for ai, ai_bits in sorted_bits:
        print((ai, ai_bits), end=' ')
    print()

    result = or_sum - and_sum
    print(f"{or_sum=}")
    print(f"{and_sum=}")
    print(f"{result=}")
    
    return result

def main():
    t = readInt() if MULTI_TEST else 1

    for _ in range(t):
        ans = solve()
        print(ans)

if __name__ == "__main__":
    main()
