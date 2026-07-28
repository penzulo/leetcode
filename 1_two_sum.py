"""
Problem URL: https://leetcode.com/problems/two-sum/
"""

import unittest
from typing import Self


class Solution:
    @staticmethod
    def twoSum(nums: list[int], target: int) -> list[int]:
        """
        Return indices of two numbers that add up to target.

        Uses a hash map to store seen values for O(1) lookups. For each
        element, check if its complement (target - num) has been seen.

        Time  O(n) — single pass over the array.
        Space O(n) — at most n entries in the hash map.
        """
        matches: dict[int, int] = {}

        for index, num in enumerate(nums):
            complement = target - num
            if complement in matches:
                return [matches[complement], index]

            matches[num] = index

        return []


class TestSolution(unittest.TestCase):
    def test_simple_cases(self: Self):
        self.assertEqual(Solution.twoSum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(Solution.twoSum([3, 2, 4], 6), [1, 2])
        self.assertEqual(Solution.twoSum([3, 3], 6), [0, 1])


if __name__ == "__main__":
    unittest.main()
