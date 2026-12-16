
class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy=ListNode(0,head)
        current=head
        count=head
        prev=dummy
        while count and count.next:
            prev=current
            current=current.next
            count=count.next.next
        
        prev.next=current.next
        return dummy.next
        
       
