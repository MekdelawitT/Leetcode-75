# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        counter=head
        left=[]
        current=head
        while counter and counter.next:
            left.append(current.val)
            counter=counter.next.next
            current=current.next
        summ=0
        while current:
            x=left.pop()
            if x+current.val>summ:
                summ=x+current.val
            current=current.next
        return summ
        


        
