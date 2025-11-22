# algorithms/cargo_backtracking.py

from typing import List, Optional, Tuple

def find_subset_for_capacity(sizes: List[int], capacity: int) -> Optional[List[int]]:
    """
    Find a subset of sizes whose sum <= capacity maximizing sum (greedy by backtracking).
    Returns list of selected sizes or None if no non-empty subset fits (or [] if empty allowed).
    This is a classic backtracking/subset-sum search with pruning.
    """
    n = len(sizes)
    best = {"sum": -1, "subset": None}  # track best found <= capacity

    # sort with indices to help pruning by trying bigger items first (optional)
    indexed = sorted(enumerate(sizes), key=lambda x: x[1], reverse=True)
    vals = [v for (_, v) in indexed]

    # prefix sums for pruning (max possible remaining)
    prefix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        prefix[i] = prefix[i + 1] + vals[i]

    def backtrack(i: int, current_sum: int, picked: List[int]):
        # prune if even taking all remaining can't beat current best
        if current_sum + prefix[i] <= best["sum"]:
            return

        if current_sum <= capacity and current_sum > best["sum"]:
            best["sum"] = current_sum
            best["subset"] = picked.copy()
            # early exit if perfect fit
            if best["sum"] == capacity:
                return

        if i == n:
            return

        # try include vals[i]
        v = vals[i]
        if current_sum + v <= capacity:
            picked.append(v)
            backtrack(i + 1, current_sum + v, picked)
            picked.pop()
            if best["sum"] == capacity:
                return

        # try exclude
        backtrack(i + 1, current_sum, picked)
        return

    backtrack(0, 0, [])
    return best["subset"]

def can_fit_all_packages(sizes: List[int], capacity: int) -> bool:
    """
    Simple 'all-or-none' check: returns True if sum(sizes) <= capacity.
    """
    return sum(sizes) <= capacity
