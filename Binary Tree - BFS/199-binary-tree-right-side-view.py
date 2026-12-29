from collections import deque
class Solution(object):
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        ans=[]
        if not root:
            return ans
        q=deque()
        q.append(root)
        while q:
            for i in range(len(q)):
                current=q.popleft()
                if i==0:
                    ans.append(current.val)
                if current.right:
                    q.append(current.right)
                if current.left:
                    q.append(current.left)
        return ans
