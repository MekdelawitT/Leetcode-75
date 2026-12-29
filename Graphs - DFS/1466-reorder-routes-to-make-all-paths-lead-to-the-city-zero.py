# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def deleteNode(self, root, key):
        """
        :type root: Optional[TreeNode]
        :type key: int
        :rtype: Optional[TreeNode]
        """
        current=root
        parent=None
    
        while current: 
            if current.val>key:
                parent=current
                current=current.left
                
            elif current.val<key:
                parent=current
                current=current.right
               
            else:
                
                if current.right:
                    y=current.left
                    if parent==None:
                        root=current.right
                    elif parent.left==current:
                        parent.left=current.right
                    else:
                        parent.right=current.right
                    current=current.right
                    while current.left:
                        current=current=current.left
                    current.left=y

                else:
                    if parent==None:
                        root=current.left
                    elif parent.left==current:
                        parent.left=current.left
                    else:
                        parent.right=current.left
                    current=current.left
                    
                        
                break

        return root

        
