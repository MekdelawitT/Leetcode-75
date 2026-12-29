# 1161. Maximum Level Sum of a Binary Tree — Medium — Binary Tree-BFS

## Accepted code (language: Python)

```python
from collections import deque

class Solution(object):
    def maxLevelSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        maxx=float("-inf")
        current=root
        queue=deque()
        queue.append(root)
        ans=0
        count=0
        while queue:
            count+=1
            summ=0
            for i in range(len(queue)):
                current=queue.popleft()
                summ+=current.val
                if current.right:
                    queue.append(current.right)
                if current.left:
                    queue.append(current.left)
            if summ>maxx:
                ans=count
                maxx=summ
            
        return ans
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a binary tree, return the level number. Where the sum of the node values in that level is the maximal.

### 2. Key idea/pattern.

I created a queue and appended the root node. Then as long as the queue is not empty I incremented count by 1 to indicate the level numbers. And i initialized summ to 0, which will store the sum of the current level.

I then iterated through a loop for the length of the queue and at each iteration i popped the first node in the queue and added its value onto summ. I then appended the right and left nodes of the current node if they exist. After the loop if the previous maximum sum was less than summ, I updated the maximum to the value of summ and assigned the current level number to ans.

### 3. Step-by-step approach.

1. Create a variable maxx and initialize it to negative infinity.
2. Create a variable current and assign the root node to it.
3. Create a queue and append the root node to it.
4. Initialize two variables ans and count to 0.
5. As long as the queue is not empty increment count by 1 and initialize summ to 0.
6. Iterate through a loop for the length of the queue.
   - At each iteration pop the first node in the queue and assign it to current.
   - Increment summ by the value of the current node.
   - Check if the current node has a right node, if so append it to the queue.
   - Check if the current node has a left node, if so append it to the queue.
7. After the loop check if maxx is less than summ, if so update ans and maxx to the values of count and summ respectively.
8. After the while loop return ans.

### 4. Walkthrough.

root = [1,7,0,7,-8,null,null]

maxx=-inf

queue=[1]

ans=0

count=0

| count | current | queue | summ |
|---|---|---|---|
| 1 | 1 | [0,7] | 1 |
| 2 | 0 | [7] | 0 |
| 2 | 7 | [-8,7] | 7 |
| 3 | -8 | [7] | -8 |
| 3 | 7 | [] | -1 |

### 5. Complexity.

**Time: O(n)** - I visited each node once. Appending and popping from the queue take a constant time.

**Space: O(n)** -I created a queue which takes O(n) at worst. I created a few variables – maxx, current, ans, count and summ which take O(1) space

### 6. Edge cases.

- If the tree has only one node, return 1.
- If the tree contains only negative values, the code still works since I initialized maxx to negative infinity.
- If two levels have the same maximum sum, I used greater than instead of greater than or equal to, so that the small level number will be the answer.

### 7. Attempts and mistakes.

No significant attempts and mistakes.
