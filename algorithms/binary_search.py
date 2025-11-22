def find_best_fit_bin(bins, package_size):
    """
    Binary search to find the smallest bin with capacity >= package_size
    """
    left, right = 0, len(bins) - 1
    best = None

    while left <= right:
        mid = (left + right) // 2
        if bins[mid].capacity >= package_size:
            best = bins[mid]
            right = mid - 1
        else:
            left = mid + 1

    return best

