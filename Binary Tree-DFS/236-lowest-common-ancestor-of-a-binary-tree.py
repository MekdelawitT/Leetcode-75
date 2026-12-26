class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """
        stack=[]
        self.find=0
        self.ans=0
        def dfs(root,p,q):
            if root:
                added=False
                
                if (root.left or root.right) and self.find==0:
                    stack.append(root)
                    added=True
                if p==root or q==root:
                    self.find+=1
                    if self.find==2:
                        self.ans=stack[-1]
                        return True
                 
                if dfs(root.left,p,q):
                    return True
                if dfs(root.right,p,q):
                    return True
                if added:
                    stack.pop()
                
            else:
                return False
        dfs(root,p,q)
        return self.ans
