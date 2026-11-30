# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.order = []
        def inOrderTraversal(node):
            if not node:
                return
            else:
                inOrderTraversal(node.left)
                self.order.append(node.val)
                inOrderTraversal(node.right)
        inOrderTraversal(root)
        return self.order[k-1]