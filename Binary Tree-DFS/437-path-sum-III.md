
# 437. Path Sum III — Medium — Binary Tree-DFS

## Accepted code (language: Python)

```python
from collections import deque

class Solution(object):
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: int
        """
        self.ans=0
        dic={0:1}
        summ=0
        def dfs(root,summ,targetSum):
            if root:
                summ+=root.val
                if summ-targetSum in dic and dic[summ-targetSum]>0:
                    self.ans+=dic[summ-targetSum]
                
                if summ not in dic:
                    dic[summ]=0
                dic[summ]+=1
                dfs(root.left,summ,targetSum)
                dfs(root.right,summ,targetSum)
                dic[summ]-=1
                
        dfs(root,summ,targetSum)
        return self.ans
```

## Proof

![Uploading image.png…]()


### 1. Problem in my own words.

Given a binary tree and a target sum, return the number of paths where the values of the nodes in the path added together give the target sum. The path can start and end at any node.

### 2. Key idea/pattern.

I created a self.ans variable to count the number of paths, a summ variable to store the sum of the nodes encountered and a dictionary to store the sums and the number of times they occurred. Then I used a recursive function and as long as the node is not None, I added the value of the current node to summ and checked if summ - targetSum exists in the dictionary. If so, I incremented self.ans by the number of times it occurred since it means we have found paths whose sum is equal to targetSum.

I then added summ to the dictionary or increased its occurrence by 1 if it already exists. I called the function for the left and right nodes of the current node by giving summ and targetSum as parameters. After both recursive calls, I decreased the occurrence of summ by 1 so that the sums encountered in one path wouldn't affect the other paths.

### 3. Step-by-step approach.

1. Create a variable self.ans and summ and a dictionary dic and initialize them to 0.
2. Create a recursive function dfs that takes root, summ and targetSum as parameters.
3. If the node is not None, add the value of the current node to summ.
4. Check if summ - targetSum is in the dictionary and its value is greater than 0.
5. If so, add its value to self.ans.
6. If summ is not in the dictionary, add it to the dictionary with a value of 0.
7. Increment the value of summ in the dictionary by 1.
8. Call the function for both the left and right nodes.
9. decrement the value of summ in the dictionary by 1.
10. Outside the function, call the function by passing root, summ and targetSum.
11. Return self.ans.

### 4. Walkthrough.

**Example:** `root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8`

`dic={0:1}`

`self.ans=0`

| Node | summ | dic | targetSum | self.ans |
|---|---|---|---|---|
| 10 | 10 | {0:1, 10:1} | 8 | 0 |
| 5 | 15 | {0:1, 10:1, 15:1} | 8 | 0 |
| 3 | 18 | {0:1, 10:1, 15:1, 18:1} | 8 | 1 |
| 3 | 21 | {0:1, 10:1, 15:1, 18:1, 21:1} | 8 | 1 |
| -2 | 16 | {0:1, 10:1, 15:1, 18:1, 21:0, 16:1} | 8 | 1 |
| 2 | 17 | {0:1, 10:1, 15:1, 18:0, 21:0, 16:0, 17:1} | 8 | 1 |
| 1 | 18 | {0:1, 10:1, 15:1, 18:1, 21:0, 16:0, 17:1} | 8 | 2 |
| -3 | 7 | {0:1, 10:1, 15:0, 18:0, 21:0, 16:0, 17:0, 7:1} | 8 | 2 |
| 11 | 18 | {0:1, 10:1, 15:0, 18:1, 21:0, 16:0, 17:0, 7:1} | 8 | 3 |

Return self.ans

### 5. Complexity.

**Time: O(n)** - I visited each node once. The if condition and searching in the dictionary take a constant time.

**Space: O(h+n)** - I created a few variables – self.ans and summ. I used a recursive function which takes O(h) space where h is the height of the tree. I also created a dictionary which take O(n) space.

### 6. Edge cases.

- If the tree is empty, return 0.
- If no path has a sum equal to targetSum, return 0.
- If the tree contains negative values or zeros, the prefix sum approach still works.

### 7. Attempts and mistakes.

On my first attempt, I used a set to store the prefix sums encountered. But I realized that the same prefix sum could occur multiple times.I was also not removing the prefix sums when backtracking.

Then I used a dictionary to store each prefix sum and its frequency and decremented its frequency when backtracking. However, I was incrementing self.ans by 1 instead of the frequency of summ-targetSum.
