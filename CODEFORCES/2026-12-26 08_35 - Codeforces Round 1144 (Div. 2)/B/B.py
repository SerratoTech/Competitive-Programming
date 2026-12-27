from sys import stdin

MULTI_TEST = True


def readLine():
    return stdin.readline().strip()


def readInt():
    return int(readLine())


def readInts():
    return list(map(int, readLine().split()))


def solve():
    """Determine the winner under optimal play.

    Optimal strategy
    ----------------
    Each player must transfer a number of caps within their respective
    interval [l1, r1] or [l2, r2] and discard one additional cap.

    Consider two otherwise identical game states in which a player has
    d >= 0 more caps and their opponent has d fewer caps.

    Any winning strategy available in the original state remains valid
    in the more favorable state: the player has enough caps to reproduce
    every move prescribed by the original strategy, while the opponent
    cannot perform any move that was unavailable in the original state.

    Furthermore, applying identical moves to both states preserves
    this difference in resources throughout the game.

    Consequently, transferring additional caps beyond the minimum
    required can never improve a player's position. Every additional
    cap transferred simultaneously decreases the player's own resources
    and increases the opponent's resources.

    Therefore, an optimal strategy always exists in which:

        Fish transfers exactly l1 caps.
        Cat transfers exactly l2 caps.

    The upper bounds r1 and r2 merely determine which additional
    transfers are legal. Since those additional transfers provide no
    strategic advantage, neither upper bound affects the winner.

    Mathematical model
    ------------------
    Define a round as one move by Fish followed by one move by Cat.

    During each completed round, Fish transfers l1 caps, receives l2
    caps, and discards one cap. Similarly, Cat transfers l2 caps,
    receives l1 caps, and discards one cap.

    Their respective net changes are:

        delta_F = l2 - l1 - 1
        delta_C = l1 - l2 - 1

    Let d = l2 - l1. After k completed rounds, their cap counts are:

        F(k) = n + k(d - 1)
        C(k) = m - k(d + 1)

    Adding both equations gives:

        F(k) + C(k) = n + m - 2k

    Since every move discards exactly one cap, the total number of caps
    strictly decreases. Consequently, the game must eventually end.

    Case 1: n < l1 + 1
    -------------------
    Fish needs at least l1 caps to transfer to Cat and one additional
    cap to discard.

    If n < l1 + 1, Fish cannot perform its first move.

    Winner: Cat.

    Case 2: m + l1 < l2 + 1
    ------------------------
    After Fish successfully performs its first move, Cat possesses
    m + l1 caps.

    Cat needs at least l2 caps to transfer to Fish and one additional
    cap to discard.

    If m + l1 < l2 + 1, Cat cannot perform its first move.

    Winner: Fish.

    Case 3: l1 == l2 and n > m + l1
    --------------------------------
    When l1 = l2 = l, both players transfer the same number of caps.
    The transfers cancel out, and each player loses exactly one cap
    per completed round.

    Substituting d = 0 into the mathematical model:

        F(k) = n - k
        C(k) = m - k

    Fish can perform its next move if:

        F(k) >= l + 1
        n - k >= l + 1
        k < n - l

    After Fish transfers l caps, Cat can perform its next move if:

        C(k) + l >= l + 1
        m - k + l >= l + 1
        k < m

    Thus, the maximum number of moves each player can sustain is:

        F_max = n - l
        C_max = m

    Since Fish moves first, Fish must sustain strictly more moves
    than Cat to win:

        F_max > C_max
        n - l > m
        n > m + l

    When this inequality holds, Cat exhausts its available moves
    before Fish does.

    Winner: Fish.

    Case 4: l1 == l2 and n <= m + l1
    ---------------------------------
    Following the previous derivation, when both players transfer
    the same number of caps:

        F_max = n - l
        C_max = m

    Fish cannot sustain more moves than Cat whenever:

        F_max <= C_max
        n - l <= m
        n <= m + l

    Even when F_max = C_max, Cat wins because Fish moves first and
    is therefore the first player required to move after both players
    have exhausted their move capacities.

    Winner: Cat.

    Case 5: l1 > l2
    ----------------
    Fish transfers more caps than it receives from Cat.

    Since l1 and l2 are integers and l1 > l2:

        l1 - l2 >= 1

    Cat's net change per completed round is:

        delta_C = l1 - l2 - 1 >= 0

    Therefore, Cat's cap count is monotonically non-decreasing
    between consecutive turns.

    Since Cat can perform its first move, it can perform every
    subsequent move while the game continues.

    However, the total number of caps strictly decreases after every
    move, so the game must eventually terminate.

    As Cat never falls below the minimum number of caps required
    to perform a valid move, Fish necessarily loses first.

    Winner: Cat.

    Case 6: l1 < l2
    ----------------
    Fish receives more caps than it transfers to Cat.

    Since l1 and l2 are integers and l1 < l2:

        l2 - l1 >= 1

    Fish's net change per completed round is:

        delta_F = l2 - l1 - 1 >= 0

    Therefore, Fish's cap count is monotonically non-decreasing
    between consecutive turns.

    Since Fish can perform its first move, it can perform every
    subsequent move while the game continues.

    However, the total number of caps strictly decreases after every
    move, so the game must eventually terminate.

    As Fish never falls below the minimum number of caps required
    to perform a valid move, Cat necessarily loses first.

    Winner: Fish.

    Complexity analysis
    -------------------
    Time complexity:  O(1) per test case.
    Space complexity: O(1) auxiliary space.
    """
    n, m, l1, r1, l2, r2 = readInts()
    # winner = 0

    if n < l1 + 1:
        winner = 1
    elif m + l1 < l2 + 1:
        winner = 0
    elif l1 == l2 and n > (m + l1):
        winner = 0
    elif l1 == l2 and n <= (m + l1):
        winner = 1
    elif l1 > l2:
        winner = 1
    else:
        winner = 0

    ans = "Fish" if winner == 0 else "Cat"
    print(ans)


def main():
    t = readInt()

    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
