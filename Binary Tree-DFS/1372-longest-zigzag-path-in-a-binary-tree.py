class Solution(object):
    def longestZigZag(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.max=0
        def zigzag(node,direction,count):
            if node:
                if direction=="left":
                    zigzag(node.left,"right",count+1)
                    zigzag(node.right,"left",1)
                else:
                    zigzag(node.right,"left",count+1)
                    zigzag(node.left,"right",1)

            else:
                self.max=max(self.max,count-1)
        zigzag(root, "right", 0)
        return self.max
