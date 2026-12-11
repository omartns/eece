
from typing import List, Tuple


def partition_suitcases(weights: List[int]) -> Tuple[List[int], List[int], int]:
    """
    Partition suitcase weights into two groups minimizing the weight difference.
    Returns (driver1_suitcases, driver2_suitcases, min_difference).
    """
    m = len(weights)
    total = sum(weights)
    target = total // 2

    # dp[i][w] is True if sum w can be formed using the first i suitcases
    dp = [[False] * (target + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = True

    for i in range(1, m + 1):
        wi = weights[i - 1]
        for w in range(1, target + 1):
            dp[i][w] = dp[i - 1][w]
            if wi <= w and dp[i - 1][w - wi]:
                dp[i][w] = True

    # Find the closest achievable weight to total / 2
    best_w = target
    while best_w >= 0 and not dp[m][best_w]:
        best_w -= 1

    # Backtrack to find which suitcases go to each driver
    driver1, driver2 = [], []
    w = best_w
    for i in range(m, 0, -1):
        wi = weights[i - 1]
        if wi <= w and dp[i - 1][w - wi]:
            driver1.append(wi)
            w -= wi
        else:
            driver2.append(wi)

    driver1.reverse()
    driver2.reverse()
    diff = abs(sum(driver1) - sum(driver2))
    return driver1, driver2, diff


def main():
    raw = input("Enter suitcase weights separated by spaces (e.g. 3 1 4 2 2 1): ").strip()
    weights = [int(x) for x in raw.split()] if raw else []
    d1, d2, diff = partition_suitcases(weights)
    print(f"Driver 1 ({sum(d1)}): {d1}")
    print(f"Driver 2 ({sum(d2)}): {d2}")
    print(f"Difference: {diff}")


if __name__ == "__main__":
    main()
