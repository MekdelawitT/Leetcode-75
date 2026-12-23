# 1448. Count Good Nodes in Binary Tree  Medium   Binary Tree-DFS

Accepted code (language: Python 3)

```python
class Solution(object):
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """

        maxx=float("-inf")
        self.ans=0
        def dfs(root,maxx):
            if root:
                if root.val>=maxx:
                    self.ans+=1
                    maxx=root.val
                dfs(root.left,maxx)
                dfs(root.right,maxx)
        dfs(root,maxx)
        return self.ans
```

**Proof:**

<img width="666" height="369" alt="image" src="https://github.com/user-attachments/assets/d016c0ba-d031-496a-8b29-57d754a7a13d" />


## 1. Problem in my own words.

Given a binary tree, return the number of good nodes. A good node is a node whose value is greater than or equal to all the nodes above it in the path starting from the root.

## 2. Key idea/pattern.

I created a self.ans variable to count the number of good node and a maxx variable to store the maximum value of a node encountered. Then i used a recursive function and as long as the node is not None, I checked if the current maximum is less than or equal to the value of the current node. If so I incremented self.ans by 1 since it means we have found a good node and updated maxx to teh value of teh current node. I called the function for the left and right nodes of the node and giving maxx as a parameter. This makes each path to keep its own maxx value. Outside a function, i called the function by giving the root node and the neagtive infinity as its parameters

## 3. Step-by-step approach.

1. Create a variable maxx and initialize it to negative infinity.
2. Create a variable self.ans and initialize it to 0.
3. Create a recursive function dfs that takes root and maxx as parameters.
4. If the node is not None, check if the value of the current node is greater than or equal to maxx.
5. If so, increment self.ans by 1 and update maxx to the value.
6. Call the function for both the left and right nodes by passing maxx.
7. Outside the function, call the function by passing root and maxx.
8. Return self.ans.

## 4. Walkthrough.

root = [3,3,null,4,2]

Maxx=-inf

Self.ans=0

| current | maxx | Self.ans |
|---|---|---|
| 3 | 3 | 1 |
| 3 | 3 | 2 |
| 4 | 4 | 3 |
| 2 | 3 | 3 |

Return self.ans

## 5. Complexity.

Time: O(n) - I visited each node once. The if condition take a constant time.

Space: O(h) -I created a few variables – self.ans and maxx. I used a recursive function which takes O(h) space where h is the height of the tree.

## 6. Edge cases.

If the tree has only one node, return 1.

If all the nodes have the same value, return the total number of nodes..

If the tree contains negative values, the code still works since I initialized maxx to negative infinity.

## 7. Attempts and mistakes.

On my first attempt, I used a stack to store all the values of the nodes above the current node. I compared the maximum value in the stack with the current node's value and popped the value at the end. It worked, but was slow
