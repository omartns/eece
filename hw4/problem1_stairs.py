def count_ways(n: int, k: int) -> int:
    """Return the number of ways to climb n steps taking 1..k steps at a time."""
    if n < 0 or k <= 0:
        return 0
    if n == 0:
        return 1

    dp = [0] * (n + 1)
    dp[0] = 1
    window_sum = 1  # Sum of the last k entries in dp

    for i in range(1, n + 1):
        dp[i] = window_sum
        window_sum += dp[i]
        if i >= k:
            window_sum -= dp[i - k]

    return dp[n]


def main():
    n = int(input("Enter number of steps (n): ").strip())
    k = int(input("Enter max hop size (k): ").strip())
    print(f"Number of ways to climb {n} steps (1..{k} at a time): {count_ways(n, k)}")


if __name__ == "__main__":
    main()
