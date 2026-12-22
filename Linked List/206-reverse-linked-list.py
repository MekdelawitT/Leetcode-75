# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head or not head.next:
            return head
        prev=head
        current=head.next
        head.next=None
        while current.next:
            x=current.next
            current.next=prev
            prev=current
            current=x
        current.next=prev
        return current
            
            
        
