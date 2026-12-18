
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:

        # Find the node before index a
        prev = list1
        for _ in range(a - 1):
            prev = prev.next

        # Find the node after index b
        after = prev
        for _ in range(b - a + 2):
            after = after.next

        # Connect list1 to list2
        prev.next = list2

        # Find the last node of list2
        curr = list2
        while curr.next:
            curr = curr.next

        # Connect list2 to the remaining part of list1
        curr.next = after

        return list1
        #time and space is O(b+k) and O(1) respectively
