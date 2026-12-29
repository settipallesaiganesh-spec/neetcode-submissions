class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':

        def dfs(node):
            curr = node
            last = None

            while curr:
                next_node = curr.next

                if curr.child:
                    child_head = curr.child
                    child_tail = dfs(child_head)

                    # Connect current node to child list
                    curr.next = child_head
                    child_head.prev = curr
                    curr.child = None

                    # Connect child tail to original next node
                    if next_node:
                        child_tail.next = next_node
                        next_node.prev = child_tail

                    last = child_tail
                else:
                    last = curr

                curr = next_node

            return last

        if not head:
            return None

        dfs(head)
        return head
        #time and space is O(n) and O(d) respectively