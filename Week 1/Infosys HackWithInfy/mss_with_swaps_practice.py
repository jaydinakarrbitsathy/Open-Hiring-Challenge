"""Practice starter for the HackWithInfy problem: MSS with Swaps.

The screenshot contains the problem statement, constraints and examples. This
file keeps the basic maximum-subarray part executable while leaving the swap
selection step explicit for further practice.
"""


def maximum_subarray_sum(values):
    """Return the best contiguous-subarray sum using Kadane's algorithm."""
    if not values:
        return 0

    best_ending_here = best_so_far = values[0]
    for value in values[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far


def solve():
    """Read one practice input and show the baseline before applying swaps.

    The full challenge still needs the swap-selection logic from the complete
    statement. Keeping that step separate makes it easier to test the baseline
    and then add the chosen swap strategy without hiding assumptions.
    """
    data = list(map(int, input().split()))
    if len(data) < 2:
        raise ValueError("Expected n and k on the first line")

    n, _k = data
    values = list(map(int, input().split()))
    if len(values) != n:
        raise ValueError(f"Expected {n} array values, received {len(values)}")

    print(maximum_subarray_sum(values))


if __name__ == "__main__":
    solve()
