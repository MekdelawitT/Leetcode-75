# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def maxLevelSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        maxx=float("-inf")
        current=root
        queue=deque()
        queue.append(root)
        ans=0
        count=0
        while queue:
            count+=1
            summ=0
            for i in range(len(queue)):
                current=queue.popleft()
                summ+=current.val
                if current.right:
                    queue.append(current.right)
                if current.left:
                    queue.append(current.left)
            if summ>maxx:
                ans=count
                maxx=summ
            
        return ans
