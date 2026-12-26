from collections import deque
class Solution(object):
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: int
        """
        self.ans=0
        dic={0:1}
        summ=0
        def dfs(root,summ,targetSum):
            if root:
                summ+=root.val
                if summ-targetSum in dic and dic[summ-targetSum]>0:
                    self.ans+=dic[summ-targetSum]
                
                if summ not in dic:
                    dic[summ]=0
                dic[summ]+=1
                dfs(root.left,summ,targetSum)
                dfs(root.right,summ,targetSum)
                dic[summ]-=1
                

        dfs(root,summ,targetSum)
        return self.ans
    
