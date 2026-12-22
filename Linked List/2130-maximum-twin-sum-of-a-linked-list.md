# 2130. Maximum Twin Sum of a Linked List — Medium — Linked List

## Accepted code (language: Python 3)

```python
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
```

## Proof:

<img width="668" height="380" alt="image" src="https://github.com/user-attachments/assets/61ac5cba-6afb-403a-b3f8-b94dbae20e43" />



## 1. Problem in my own words.

Given a linked list, return the maximum twin sum. Two nodes are called twins if they are at indices i and n - 1 - i.

## 2. Key idea/pattern.

I created a list and iterated through the linked list till I got to the middle node (I used two pointers fast and slow to achieve this). I appended each node's value till the middle node to the list.

Then I iterated through the other half of the linked list and calculated the sum of the last element popped from the list and the current element of the linked list. Then I compared each sum with the stored maximum sum. Lastly, I returned the maximum twin sum.

## 3. Step-by-step approach.

1. Create a counter variable and make it point to head.
2. Create an empty list left.
3. Create a current variable and make it point to head.
4. While counter and counter.next exist:
   - Append the current node value to left.
   - Make counter point to counter.next.next.
   - Make current point to current.next.
5. Create a summ integer and set it to 0.
6. While current exists (current initially points to the middle node):
   - Pop the last element of left and save it in x.
   - If x plus the current node's value is greater than summ, update summ to their sum.
   - Make current point to current.next.
7. Return summ.

## 4. Walkthrough.

head = [5,4,2,1]

left = [], counter = 5, current = 5

| counter | current | left  |
|---------|---------|-------|
| 5       | 5       | [5]   |
| 2       | 4       | [5,4] |

current = 2, summ = 0

| current | x | left | summ |
|---------|---|------|------|
| 2       | 4 | [5]  | 6    |
| 1       | 5 | []   | 6    |

Return summ.

## 5. Complexity.

**Time:** O(n) - I iterated through half of the linked list first, which takes O(n/2). Then on the second while loop, I iterated through the other half of the linked list, which takes O(n/2). In total, it becomes O(n). Appending and popping from the list takes O(1) amortized time.

**Space:** O(n) - I created a few variables and a list which takes O(n/2) space, which becomes O(n).

## 6. Edge cases.

- Since the linked list has an even number of elements, I don't have to consider an additional middle node.
- If the linked list has only two elements, I append the first element to left and add it to the second element.

## 7. Attempts and mistakes.

No significant attempts and mistakes.
