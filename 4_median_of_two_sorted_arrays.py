"""
Problem URL: https://leetcode.com/problems/median-of-two-sorted-arrays/

Given two sorted arrays nums1 and nums2 of size m and n, return the median
of the two sorted arrays. Overall runtime complexity should be O(log (m+n)).

This solution uses the merge step from merge sort (O(m+n)) to combine the
two sorted arrays into one, then computes the median from the merged result.
"""

import unittest
from typing import Self


class Solution:
    def findMedianSortedArrays(self: Self, nums1: list[int], nums2: list[int]) -> float:
        """
        Return the median of two sorted arrays.

        Merges both arrays in sorted order using a two-pointer merge (like
        merge sort's merge step), then computes the median on the result.

        Step-by-step for nums1=[1,3], nums2=[2]:

            i  j  nums1[i]  nums2[j]  result       action
            0  0    1          2        []          pick 1 from nums1
            1  0    3          2        [1]         pick 2 from nums2
            1  1    3         out       [1,2]       nums2 exhausted
            —  —   drained     —       [1,2,3]     append remainder

            merged = [1, 2, 3], length = 3 (odd) → median = 2

        Step-by-step for nums1=[1,2], nums2=[3,4]:

            i  j  nums1[i]  nums2[j]  result       action
            0  0    1          3        []          pick 1 from nums1
            1  0    2          3        [1]         pick 2 from nums1
            2  0   drained     3        [1,2]       nums1 exhausted
            —  —     —         —       [1,2,3,4]   append remainder

            merged = [1, 2, 3, 4], length = 4 (even) → (2+3)/2 = 2.5

        Time  O(m+n) — two-pointer merge traverses each array once.
        Space O(m+n) — merged array holds all elements.
        """
        i: int = 0
        j: int = 0
        result: list[int] = []

        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                result.append(nums1[i])
                i += 1
            else:
                result.append(nums2[j])
                j += 1

        result.extend(nums1[i::])
        result.extend(nums2[j::])

        return self._find_median(result, len(result))

    @staticmethod
    def _find_median(sample: list[int], length: int) -> float:
        """Compute the median of a sorted list.

        For odd length, return the middle element. For even length, return
        the average of the two middle elements.
        """
        mid = length // 2
        if length % 2 != 0:
            return sample[mid]

        return (sample[mid - 1] + sample[mid]) / 2


class TestSolution(unittest.TestCase):
    def test_some_case(self: Self):
        sol = Solution()
        self.assertEqual(sol.findMedianSortedArrays([1, 3], [2]), 2.0)
        self.assertEqual(sol.findMedianSortedArrays([1, 2], [3, 4]), 2.5)


if __name__ == "__main__":
    unittest.main()
