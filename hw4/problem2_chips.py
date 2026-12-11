
from typing import List, Tuple


def compute_run_ends(stack: str) -> List[int]:
    """For each index i, return the first index > i with a different color."""
    m = len(stack)
    run_end = [m] * m
    for i in range(m - 1, -1, -1):
        if i + 1 < m and stack[i] == stack[i + 1]:
            run_end[i] = run_end[i + 1]
        else:
            run_end[i] = i + 1
    return run_end


def solve_poker_chips(stack1: str, stack2: str) -> Tuple[int, List[str]]:
    """
    Find the minimum number of turns and optimal color sequence to clear
    two stacks of poker chips. Runs in O(n^2) time and space.
    """
    n1, n2 = len(stack1), len(stack2)
    end1 = compute_run_ends(stack1)
    end2 = compute_run_ends(stack2)

    INF = float("inf")
    dp = [[INF] * (n2 + 1) for _ in range(n1 + 1)]
    choice = [[None] * (n2 + 1) for _ in range(n1 + 1)]
    dp[n1][n2] = 0

    for i in range(n1, -1, -1):
        for j in range(n2, -1, -1):
            if i == n1 and j == n2:
                continue

            candidates = set()
            if i < n1:
                candidates.add(stack1[i])
            if j < n2:
                candidates.add(stack2[j])

            for color in candidates:
                ni = end1[i] if (i < n1 and stack1[i] == color) else i
                nj = end2[j] if (j < n2 and stack2[j] == color) else j
                cost = 1 + dp[ni][nj]
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    choice[i][j] = (color, ni, nj)

    # Reconstruct optimal strategy
    moves = []
    i, j = 0, 0
    while i < n1 or j < n2:
        color, ni, nj = choice[i][j]
        moves.append(color)
        i, j = ni, nj

    return int(dp[0][0]), moves


def main():
    s1 = input("Enter stack 1 (top to bottom, e.g. RRGG): ").strip().upper()
    s2 = input("Enter stack 2 (top to bottom, e.g. GBBB): ").strip().upper()
    min_turns, moves = solve_poker_chips(s1, s2)
    print(f"Minimum turns: {min_turns}")
    print(f"Best strategy: {' -> '.join(moves)}")


if __name__ == "__main__":
    main()
