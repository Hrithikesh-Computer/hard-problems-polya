def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the median of two sorted arrays in O(log(min(m, n))) time."""
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    left, right = 0, m
    while left <= right:
        i = (left + right) // 2
        j = (m + n + 1) // 2 - i

        left1 = nums1[i - 1] if i else -(10**30)
        right1 = nums1[i] if i < m else 10**30
        left2 = nums2[j - 1] if j else -(10**30)
        right2 = nums2[j] if j < n else 10**30

        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2:
                return float(max(left1, left2))
            return (max(left1, left2) + min(right1, right2)) / 2.0
        if left1 > right2:
            right = i - 1
        else:
            left = i + 1
    raise ValueError("arrays are not sorted or not valid")
