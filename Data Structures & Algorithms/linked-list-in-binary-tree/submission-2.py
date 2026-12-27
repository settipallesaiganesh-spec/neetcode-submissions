class Solution:
    def isSubPath(self, head: Optional[ListNode], root: Optional[TreeNode]) -> bool:

        def check(node, curr):
            if not curr:
                return True

            if not node:
                return False

            if node.val != curr.val:
                return False

            return check(node.left, curr.next) or check(node.right, curr.next)

        def dfs(node):
            if not node:
                return False

            if check(node, head):
                return True

            return dfs(node.left) or dfs(node.right)

        return dfs(root)
        #time and space is O(n*l) and O(h+l) respectively