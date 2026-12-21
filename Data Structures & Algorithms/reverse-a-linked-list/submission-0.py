# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None
        curr = head

        while curr:
            temp = curr.next       # Store next node
            curr.next = prev       # Reverse the pointer
            prev = curr            # Move prev forward
            curr = temp            # Move curr forward

        return prev
        #time and space is O(n) and O(1) respectively
