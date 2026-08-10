"""
Problem URL: https://leetcode.com/problems/longest-palindromic-substring/description/

Given a string `s`, return the longest palindromic substring in `s`.

Each character (and each gap between characters) is treated as a potential
palindrome center. Expand outward from the center while both sides match.
Track the longest palindrome found.
"""

import unittest
from typing import Self


class Solution:
    def longestPalindrome(self: Self, s: str) -> str:
        """
        Return the longest palindromic substring in s.

        For each index i, expand around two centers:
          - (i, i)     — odd-length palindrome (single char center)
          - (i, i + 1) — even-length palindrome (center between chars)

        Step-by-step for s = "babad":

            i  odd_len  even_len  max_len  start  end  window     best
            0    1         0        1       0      0    "b"        "b"
            1    3         2        3       0      2    "bab"      "bab"
            2    3         2        3       0      2    "aba"      "bab"
            3    1         2        2       0      2    —          "bab"
            4    1         0        1       0      2    —          "bab"

            (odd at i=1 expands: "b" ← a → "d" stops → "aba" is 3)
            Result: "bab" (or "aba", both valid)

        Step-by-step for s = "cbbd":

            i  odd_len  even_len  max_len  start  end  window     best
            0    1         0        1       0      0    "c"        "c"
            1    1         2        2       1      2    "bb"       "bb"
            2    1         2        2       1      2    —          "bb"
            3    1         0        1       1      2    —          "bb"

            (even at i=1 expands: b ↔ b → "bb" is 2)
            Result: "bb"

        Time  O(n²) — n centers, each expands up to n in worst case.
        Space O(1) — only indices stored.
        """
        if not s:
            return ""

        start: int = 0
        end: int = 0
        for i in range(len(s)):
            max_len = max(
                self.expand_around_center(i, i, s),
                self.expand_around_center(i, i + 1, s),
            )

            if max_len > (end - start):
                start = i - (max_len - 1) // 2
                end = i + max_len // 2

        return s[start : end + 1]

    @staticmethod
    def expand_around_center(left: int, right: int, text: str) -> int:
        """
        Return length of palindrome centered at (left, right).

        Expand outward while characters match. The loop stops one step past
        the palindrome boundaries, so length = right - left - 1.

        Trace for "racecar" starting at center i=3 (the 'e'):

            left  right  text[left]  text[right]  match?
              3     3       e            e         yes → expand
              2     4       c            c         yes → expand
              1     5       a            a         yes → expand
              0     6       r            r         yes → expand
             -1     7      out of bounds           no  → stop

            palindrome = s[0:7] = "racecar"
            right - left - 1 = 7 - (-1) - 1 = 7  ✓

        Trace for "abba" starting at center (i=1, i+1=2):

            left  right  text[left]  text[right]  match?
              1      2      b            b         yes → expand
              0      3      a            a         yes → expand
             -1      4     out of bounds           no  → stop

            palindrome = s[0:4] = "abba"
            right - left - 1 = 4 - (-1) - 1 = 4  ✓
        """
        while left >= 0 and right < len(text) and text[left] == text[right]:
            left -= 1
            right += 1

        return right - left - 1


class TestSolution(unittest.TestCase):
    sol = Solution()

    def test_odd_length(self: Self):
        result = self.sol.longestPalindrome("babad")
        self.assertEqual(len(result), 3)
        self.assertIn(result, ("bab", "aba"))
        self.assertEqual(self.sol.longestPalindrome("racecar"), "racecar")
        self.assertEqual(self.sol.longestPalindrome("a"), "a")

    def test_even_length(self: Self):
        self.assertEqual(self.sol.longestPalindrome("cbbd"), "bb")
        self.assertEqual(self.sol.longestPalindrome("abba"), "abba")

    def test_no_palindrome_over_one(self: Self):
        result = self.sol.longestPalindrome("ac")
        self.assertEqual(len(result), 1)

    def test_empty_string(self: Self):
        self.assertEqual(self.sol.longestPalindrome(""), "")

    def test_all_same_characters(self: Self):
        self.assertEqual(self.sol.longestPalindrome("aaaa"), "aaaa")


if __name__ == "__main__":
    unittest.main()
