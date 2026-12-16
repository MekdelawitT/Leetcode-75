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
        while count.next and count.next.next:
            prev=current
            current=current.next
            count=count.next.next
        if not count.next:
            prev.next=current.next
            return dummy.next
        prev.next.next=current.next.next
        return dummy.next
       
