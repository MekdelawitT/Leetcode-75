class Solution(object):
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        
        ans=[]
        self.max=0
        def rsv(root,count):
            if root:
                if count>=self.max:
                    ans.append(root.val)
                    self.max+=1

                rsv(root.right,count+1)
                rsv(root.left,count+1)
        
        rsv(root,0)
        return ans
