# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head or not head.next:
            return head
        current=head
        x=head.next
        while current.next and current.next.next:
            nex=current.next
            current.next=current.next.next
            nex.next=current.next.next  
            current=current.next
        current.next=x
        return head
