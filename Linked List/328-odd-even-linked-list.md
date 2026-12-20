# 328. Odd Even Linked List    Medium   Linked List

Accepted code (language: Python 3)

```python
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
```

Proof:

![Uploading image.png…]()


## 1. Problem in my own words.

Given a linked list, group all nodes at odd indices together, followed by nodes with even indices in their previous order. The first node is considered an odd indice. Return the linked list

## 2. Key idea/pattern.

If the linked list has at most 2 elements return it as it is. Otherwise, create a current variable and make it point to the head and another variable x that points to the next node after head. Then while current.next and current.next.next exist, save current.next in nex. Make current.next point to current.next.next, which connects the current odd-positioned node to the next odd-positioned node. Then make nex.next point to the node after that odd-positioned node. The main idea is to connect the odd-positioned nodes together and keep connecting the even-positioned nodes together. At the end, connect the last odd-positioned node to the first even-positioned node.

## 3. Step-by-step approach.

1. If head or head.next does not exist, return head.

2. Create a current variable and make it point to head.

3. Create another variable x and make it point to head.next.

4. While current.next and current.next.next exist, save current.next in nex

   - Make current.next point to current.next.next.

   - Make nex.next point to current.next.next.

   - Move current to the next node.

5. Connect the last odd-positioned node to the first even-positioned node by making current.next point to x.

6. Return head.

## 4. Walkthrough.

head = [1,2,3,4,5]

current = head

x = head.next

| Step | nex | current | x | Odd nodes | Even nodes |
| - | - | - | - | - | - |
| Start | - | 1 | 2 | 1 | 2 |
| 1 | 2 | 3 | 2 | 1 , 3 | 2 , 4 |
| 2 | 4 | 5 | 2 | 1 , 3 , 5 | 2 , 4 , None |

Return head

## 5. Complexity.

Time: O(n) - I iterated through the list once, which takes O(n).

Space: O(1) - I only created a few variables - current, x, and nex which takes constant space.

## 6. Edge cases.

If the list is empty or has only one element, I return head.

If the list has two elements, the loop does not run, and the list remains as it is.

## 7. Attempts and mistakes.

On my first attempt, I only checked if head.next did not exist. However, I didn't consider the fact that the list can be empty.

On another attempt, I used while current.next. However, current.next.next could be None.
