"""
Problem URL: https://leetcode.com/problems/add-two-numbers/
"""

import unittest
from typing import Self


class ListNode:
    def __init__(self: Self, val: int = 0, next: Self | None = None):
        self.val = val
        self.next = next


class Solution:
    @staticmethod
    def addTwoNumbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        """
        Add two numbers represented as reversed linked lists.

        Each linked list stores digits in reverse order (least significant
        first). Iterate both lists simultaneously, summing digits + carry,
        and build a new list with the result.

        Time  O(max(m, n)) — traverse both lists once.
        Space O(max(m, n)) — output list length.
        """
        carry = 0
        result = ListNode()
        current = result

        while any([l1 is not None, l2 is not None, carry != 0]):
            a = l1.val if l1 else 0
            b = l2.val if l2 else 0

            sum = a + b + carry
            carry = sum // 10
            digit = sum % 10

            current.next = ListNode(digit)
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return result.next


def build(vals: list[int]) -> ListNode | None:
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(node: ListNode | None) -> list[int]:
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result


class TestSolution(unittest.TestCase):
    def test_equal_length_lists(self: Self):
        # 342 + 465 = 807  →  [7, 0, 8]
        l1 = build([2, 4, 3])
        l2 = build([5, 6, 4])
        self.assertEqual(to_list(Solution.addTwoNumbers(l1, l2)), [7, 0, 8])

    def test_both_zero(self: Self):
        # 0 + 0 = 0  →  [0]
        l1 = build([0])
        l2 = build([0])
        self.assertEqual(to_list(Solution.addTwoNumbers(l1, l2)), [0])

    def test_varying_lengths(self: Self):
        # 9999999 + 9999 = 10009998  →  [8, 9, 9, 9, 0, 0, 0, 1]
        l1 = build([9, 9, 9, 9, 9, 9, 9])
        l2 = build([9, 9, 9, 9])
        self.assertEqual(
            to_list(Solution.addTwoNumbers(l1, l2)), [8, 9, 9, 9, 0, 0, 0, 1]
        )


if __name__ == "__main__":
    unittest.main()
