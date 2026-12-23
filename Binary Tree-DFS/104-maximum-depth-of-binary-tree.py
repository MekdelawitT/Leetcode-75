# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.maxx=0
        def dfs(root,count):
            if root:
                dfs(root.left,count+1)
                dfs(root.right,count+1)
            else:
                self.maxx=max(count,self.maxx)
        
        count=0
        dfs(root,count)
        return self.maxx
