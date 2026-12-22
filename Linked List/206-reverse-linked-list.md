# 206. Reverse Linked List — Easy — Linked List

## Accepted code (language: Python 3)

```python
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
```

## Proof:

<img width="668" height="456" alt="image" src="https://github.com/user-attachments/assets/d09294e4-5882-4e51-a8b6-8cd897d76b76" />


## 1. Problem in my own words.

Given a linked list, reverse it and return it.

## 2. Key idea/pattern.

If the linked list had no element or had only one element, I returned it as it is. Otherwise, I iterated through the linked list and made each current node's next point to the previous node. Before changing current.next, I saved the next node so I could continue iterating through the list. I also made the original head's next point to None. Lastly, I returned the last node, which is now the new head.

## 3. Step-by-step approach.

1. If head or head.next does not exist, return head.
2. Create a variable prev and make it point to head.
3. Create another variable current and make it point to the next node after head.
4. Make head.next equal to None.
5. While current.next exists, save current.next in x.
   - Make current.next point to prev.
   - Make prev equal to current.
   - Make current equal to x.
6. After the loop, make current.next point to prev.
7. Return current.

## 4. Walkthrough.

head = [1,2,3,4,5]

prev = 1, current = 2

head.next = None

| current | x | current.next | prev | current |
|---------|---|--------------|------|---------|
| 2       | 3 | 1            | 2    | 3       |
| 3       | 4 | 2            | 3    | 4       |
| 4       | 5 | 3            | 4    | 5       |

current.next = 4

Return current

## 5. Complexity.

**Time:** O(n) - I iterated through the list once, which takes O(n).

**Space:** O(1) - I only created a few variables - current, x, and prev which takes constant space.

## 6. Edge cases.

- If the linked list has no element or has only one element, I return it as it is.
- I make the original head's next point to None to avoid creating a cycle in the linked list.

## 7. Attempts and mistakes.

On my first attempt, I forgot to make head.next point to None which created a cycle.
