
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:

        curr = head.next
        result = head
        total = 0

        while curr:
            if curr.val != 0:
                total += curr.val
            else:
                result.val = total
                total = 0

                if curr.next:
                    result.next = curr.next
                    result = result.next
                else:
                    result.next = None

            curr = curr.next

        return head
        #time and space is O(n) and O(1) respectively