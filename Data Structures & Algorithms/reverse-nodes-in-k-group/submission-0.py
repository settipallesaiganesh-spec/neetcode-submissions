
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0)
        dummy.next = head

        group_prev = dummy

        while True:

            # Step 1: Check if k nodes are available
            kth = group_prev

            for i in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # Step 2: Reverse the k nodes
            prev = group_next
            curr = group_prev.next

            while curr != group_next:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            # Step 3: Connect the reversed group
            temp = group_prev.next
            group_prev.next = kth
            group_prev = temp
            #time and space is O(n) and O(1) respectively