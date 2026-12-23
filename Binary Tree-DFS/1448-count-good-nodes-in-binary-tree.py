
class Solution(object):
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """

        maxx=float("-inf")
        self.ans=0
        def dfs(root,maxx):
            if root:
                if root.val>=maxx:
                    self.ans+=1
                    maxx=root.val
                dfs(root.left,maxx)
                dfs(root.right,maxx)
        dfs(root,maxx)
        return self.ans
