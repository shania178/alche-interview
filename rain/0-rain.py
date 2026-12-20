#!/usr/bin/python3
"""
0-rain
Calculates how much rainwater is retained between walls.
"""


def rain(walls):
    """
    Calculate how many square units of water are retained after it rains.

    Args:
        walls (list): non-negative integers representing wall heights,
                      each wall having unit width 1.

    Returns:
        int: total amount of rainwater retained, 0 if walls is empty.
    """
    if not walls:
        return 0

    left, right = 0, len(walls) - 1
    left_max, right_max = walls[left], walls[right]
    total = 0

    while left < right:
        if left_max <= right_max:
            left += 1
            left_max = max(left_max, walls[left])
            total += left_max - walls[left]
        else:
            right -= 1
            right_max = max(right_max, walls[right])
            total += right_max - walls[right]

    return total
