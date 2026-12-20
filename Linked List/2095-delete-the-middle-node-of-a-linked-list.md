# 2095. Delete the Middle Node of a Linked List    Medium   Linked List

Accepted code (language: Python 3)

```python
# Definition for singly-linked list.

# class ListNode(object):

#     def __init__(self, val=0, next=None):

#         self.val = val

#         self.next = next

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
```

Proof:
![Uploading image.png…]()


## 1. Problem in my own words.

Given a linked list delete the middle node and return it.

## 2. Key idea/pattern.

I created a dummy, which is a node that can come before the head with an arbitrary value. I also created a current variable to indicate the current node and a count variable that goes twice as fast as the current and a prev variable to indicate a node that comes before current. The main idea is that if count goes twice as fast and current goes at a normal speed, when count reaches the last node, current will indicate the middle node. Then I made prev.next point to current.next which skips the middle node and deletes it from the linked list.

## 3. Step-by-step approach.

1. Create a dummy node with an arbitrary value and make it point to head.

2. Create current and count variables and make them indicate head.

3. Create a prev variable and make it indicate dummy.

4. While count and count.next exist, make prev indicate current, move current to the next node, move count two step ahead.

5. After the loop, make prev.next indicate current.next- this deletes the middle node.

Return dummy.next.

## 4. Walkthrough.

head = [1,3,4,7,1,2,6]

Dummy=0

| prev | current | count |
| - | - | - |
| 0 | 1 | 1 |
| 1 | 3 | 4 |
| 3 | 4 | 1 |
| 4 | 7 | 6 |

Prev.next=1

Return dummy.next

## 5. Complexity.

Time: O(n) - I iterated through half of the linked list, which takes O(n/2). The overall complexity becomes O(n).

Space: O(1) - I only created a few variables – prev, current and count. Creating a dummy node also takes a constant time.

## 6. Edge cases.

If the list has only one element, prev will indicate dummy and prev.next will indicate head.next which is None. This is why the existence of teh dummy node is important

If the list has an even number of elements, current indicates the second of the two middle nodes, so I delete that node.

## 7. Attempts and mistakes.

On my first attempt, I used while current and checked if count.next or count.next.next did not exist. However, I returned head, which did not remove head if the list had only one element.

On another attempt, I used while count.next and count.next.next. Then I checked where count stopped to decide whether to delete current or current.next for even and odd linked lists. This worked but was slow.
