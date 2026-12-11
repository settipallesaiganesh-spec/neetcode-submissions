class Solution:
    def leafSimilar(self, root1: Optional[TreeNode],
                    root2: Optional[TreeNode]) -> bool:

        def dfs(root, leaves):
            if not root:
                return

            # Check if current node is a leaf
            if not root.left and not root.right:
                leaves.append(root.val)
                return

            dfs(root.left, leaves)
            dfs(root.right, leaves)

        leaves1 = []
        leaves2 = []

        dfs(root1, leaves1)
        dfs(root2, leaves2)

        return leaves1 == leaves2
        #time and space is O(n+m) and O(n+m) respectively