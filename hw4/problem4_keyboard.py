
from typing import List, Tuple

# 26 letters + 10 digits + 30 prescribed punctuation characters + 1 space = 67 keys
KEYBOARD = (
    "abcdefghijklmnopqrstuvwxyz"
    "0123456789"
    "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|"
    " "
)
KEY_POS = {ch: idx for idx, ch in enumerate(KEYBOARD)}
LEFT_START = KEY_POS["a"]   # 0
RIGHT_START = KEY_POS[" "]  # 66


def min_finger_movement(text: str) -> Tuple[int, List[Tuple[str, str, int, int]]]:
    """
    Compute the minimum total finger movement to type `text` starting with
    left finger on 'a' and right finger on ' '.
    Returns (total_distance, steps), where each step is (char, finger, from_pos, to_pos).
    """
    n = len(text)
    if n == 0:
        return 0, []

    positions = []
    for ch in text:
        if ch not in KEY_POS:
            raise ValueError(f"Character {ch!r} is not on the linear keyboard.")
        positions.append(KEY_POS[ch])

    K = len(KEYBOARD)
    INF = float("inf")

    # dp[i][other][which]: min cost after typing text[0..i], where
    #   which == 0 -> Left finger is at positions[i], Right is at `other`
    #   which == 1 -> Right finger is at positions[i], Left is at `other`
    dp = [[[INF, INF] for _ in range(K)] for _ in range(n)]
    parent = [[[None, None] for _ in range(K)] for _ in range(n)]

    # Base case: type text[0]
    p0 = positions[0]
    dp[0][RIGHT_START][0] = abs(p0 - LEFT_START)
    parent[0][RIGHT_START][0] = ("L", LEFT_START, p0, None, None)

    dp[0][LEFT_START][1] = abs(p0 - RIGHT_START)
    parent[0][LEFT_START][1] = ("R", RIGHT_START, p0, None, None)

    # Transitions
    for i in range(1, n):
        prev = positions[i - 1]
        curr = positions[i]
        for other in range(K):
            # Case 0: previously Left was at `prev`, Right was at `other`
            cost0 = dp[i - 1][other][0]
            if cost0 < INF:
                # Move Left: prev -> curr (Right stays at `other`)
                c = cost0 + abs(curr - prev)
                if c < dp[i][other][0]:
                    dp[i][other][0] = c
                    parent[i][other][0] = ("L", prev, curr, other, 0)
                # Move Right: other -> curr (Left stays at `prev`)
                c = cost0 + abs(curr - other)
                if c < dp[i][prev][1]:
                    dp[i][prev][1] = c
                    parent[i][prev][1] = ("R", other, curr, other, 0)

            # Case 1: previously Right was at `prev`, Left was at `other`
            cost1 = dp[i - 1][other][1]
            if cost1 < INF:
                # Move Right: prev -> curr (Left stays at `other`)
                c = cost1 + abs(curr - prev)
                if c < dp[i][other][1]:
                    dp[i][other][1] = c
                    parent[i][other][1] = ("R", prev, curr, other, 1)
                # Move Left: other -> curr (Right stays at `prev`)
                c = cost1 + abs(curr - other)
                if c < dp[i][prev][0]:
                    dp[i][prev][0] = c
                    parent[i][prev][0] = ("L", other, curr, other, 1)

    # Find best final state
    best_cost = INF
    best_other, best_which = -1, -1
    for other in range(K):
        for which in (0, 1):
            if dp[n - 1][other][which] < best_cost:
                best_cost = dp[n - 1][other][which]
                best_other, best_which = other, which

    # Backtrack to reconstruct finger movements
    steps = []
    other, which = best_other, best_which
    for i in range(n - 1, -1, -1):
        finger, from_pos, to_pos, prev_other, prev_which = parent[i][other][which]
        steps.append((text[i], finger, from_pos, to_pos))
        other, which = prev_other, prev_which
    steps.reverse()

    return int(best_cost), steps


def main():
    text = input("Enter text to type: ")
    total_dist, steps = min_finger_movement(text)
    print(f"Minimum total finger movement: {total_dist}")
    for ch, finger, start, end in steps:
        print(f"  Type {ch!r}: move {finger} from {start} ('{KEYBOARD[start]}') "
              f"to {end} ('{KEYBOARD[end]}') [dist={abs(end - start)}]")


if __name__ == "__main__":
    main()
