class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v: i for i, v in enumerate(inorder)}
        pre = 0  # next root in preorder

        def build(lo, hi):  # builds the subtree from inorder[lo..hi]
            nonlocal pre
            if lo > hi:
                return None
            val = preorder[pre]
            pre += 1
            root = TreeNode(val)
            mid = idx[val]
            root.left = build(lo, mid - 1)
            root.right = build(mid + 1, hi)
            return root

        return build(0, len(inorder) - 1)