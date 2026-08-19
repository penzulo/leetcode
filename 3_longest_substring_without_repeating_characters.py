"""
Problem URL: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Visualisation: https://jr46mg.csb.app/
"""

import unittest
from collections import Counter
from typing import Self


class Solution:
    @staticmethod
    def lengthOfLongestSubstring(s: str) -> int:
        """
        Return length of longest substring without repeating characters.

        Uses a sliding window with two pointers (left, right) and a character
        frequency counter. Expand the right pointer on each step. When a repeat
        is detected (counter[char] > 1), shrink the window from the left until
        the repeat is gone. Track the max window size.

        Step-by-step for "abcabcbb":

            left  right  window   counter           max
              0     0    a        {a:1}              1
              0     1    ab       {a:1, b:1}         2
              0     2    abc      {a:1, b:1, c:1}    3
              0     3    abca     {a:2, b:1, c:1}    repeat 'a' → shrink
              1     3    bca      {a:1, b:1, c:1}    3
              1     4    bcab     {a:1, b:2, c:1}    repeat 'b' → shrink
              2     4    cab      {a:1, b:1, c:1}    3
              2     5    cabc     {a:1, b:1, c:2}    repeat 'c' → shrink
              3     5    abc      {a:1, b:1, c:1}    3
              3     6    abcb     {a:1, b:2, c:1}    repeat 'b' → shrink
              5     6    cb       {b:1, c:1}         3
              5     7    cbb      {b:2, c:1}         repeat 'b' → shrink
              7     7    b        {b:1}              3

            Result: 3 ("abc")

        Time  O(n) — each character visited at most twice (right expands, left shrinks).
        Space O(k) — k distinct chars in the alphabet, bounded by 26/128/256.
        """
        counter = Counter[str]()
        max_length = 0
        left = 0

        for right, char in enumerate(s):
            counter[char] += 1

            while counter[char] > 1:
                counter[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length


class TestSolution(unittest.TestCase):
    def test_simple_case(self: Self):
        self.assertEqual(Solution.lengthOfLongestSubstring("abcabcbb"), 3)
        self.assertEqual(Solution.lengthOfLongestSubstring("pwwkew"), 3)
        self.assertEqual(Solution.lengthOfLongestSubstring("x"), 1)

    def test_single_repeating_char(self: Self):
        self.assertEqual(Solution.lengthOfLongestSubstring("bbbbb"), 1)

    def test_empty_string(self: Self):
        self.assertEqual(Solution.lengthOfLongestSubstring(""), 0)


if __name__ == "__main__":
    unittest.main()
