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

    sorted_bits = []

    for ai in a:
        ai_bits = f"{ai:0{max_bits}b}"
        sorted_bits.append((ai, ai_bits))

    sorted_bits.sort(key=lambda x: x[1])
    sorted_bits.reverse()
    b = [x[0] for x in sorted_bits]

    count = [0] * max_bits
    result = float('inf')

    for i, x in enumerate(b):
        for j in range(max_bits):
            count[j] += (x >> j) & 1

        if i >= k:
            old = b[i - k]
            for j in range(max_bits):
                count[j] -= (old >> j) & 1

        if i >= k - 1:
            or_sum = 0
            and_sum = 0
            for j in range(max_bits):
                if count[j] > 0:
                    or_sum |= 1 << j
                if count[j] == k:
                    and_sum |= 1 << j

            result = min(result, or_sum - and_sum)

    return result

def main():
    t = readInt() if MULTI_TEST else 1

    for _ in range(t):
        ans = solve()
        print(ans)

if __name__ == "__main__":
    main()
