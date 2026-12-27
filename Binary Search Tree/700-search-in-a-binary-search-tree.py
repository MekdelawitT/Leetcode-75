class Solution(object):
    def searchBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        while root:
            if root.val>val:
                root=root.left
            elif root.val==val:
                return root
            else:
                root=root.right
        return None
