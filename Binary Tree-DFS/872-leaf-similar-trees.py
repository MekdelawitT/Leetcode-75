class Solution(object):
    def leafSimilar(self, root1, root2):
        """
        :type root1: Optional[TreeNode]
        :type root2: Optional[TreeNode]
        :rtype: bool
        """
        f=[]
        s=[]
        def dfs(root,x):
            if root:
                if not root.left and not root.right:
                    x.append(root.val)
                dfs(root.left,x)
                dfs(root.right,x)
        dfs(root1,f)
        dfs(root2,s)
        return f==s
