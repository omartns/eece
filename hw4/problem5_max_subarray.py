
from typing import List, Tuple


def max_subarray(arr: List[float]) -> Tuple[float, int, int]:
    """
    Find the maximum sum of any contiguous subarray in Theta(n) time.
    Returns (best_sum, start_idx, end_idx).
    If all elements are negative (or array is empty), returns (0.0, -1, -1).
    """
    best_sum = 0.0
    best_start = -1
    best_end = -1

    curr_sum = 0.0
    curr_start = 0

    for i, val in enumerate(arr):
        if curr_sum + val > 0:
            if curr_sum == 0.0:
                curr_start = i
            curr_sum += val
            if curr_sum > best_sum:
                best_sum = curr_sum
                best_start = curr_start
                best_end = i
        else:
            curr_sum = 0.0

    return best_sum, best_start, best_end


def main():
    raw = input("Enter numbers separated by spaces (e.g. 31 -41 59 26 -53 58 97 -93 -23 84): ").strip()
    arr = [float(x) for x in raw.split()] if raw else []
    best_sum, start, end = max_subarray(arr)

    if start == -1:
        print("Maximum subarray sum: 0 (empty subarray)")
    else:
        sub = arr[start : end + 1]
        print(f"Maximum subarray sum: {best_sum:g}")
        print(f"Subarray (0-based indices {start}..{end}): {sub}")


if __name__ == "__main__":
    main()
