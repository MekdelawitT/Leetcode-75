# 872. Leaf-similar Trees    Easy   Binary Tree-DFS

Accepted code (language: Python 3)

```python
class Solution(object):
    def leafSimilar(self, root1, root2):
        """
        :type root1: Optional[TreeNode]
        :type root2: Optional[TreeNode]
        :rtype: bool
        """
        f=[]
        s=[]
        def dfs(root,x):
            if root:
                if not root.left and not root.right:
                    x.append(root.val)
                dfs(root.left,x)
                dfs(root.right,x)
        dfs(root1,f)
        dfs(root2,s)
        return f==s
```

**Proof:**

<img width="664" height="369" alt="image" src="https://github.com/user-attachments/assets/87e1d9ef-daf7-40b6-9297-5f33e777543e" />


## 1. Problem in my own words.

Given two binary trees, return True if their leaf node sequences from left to right are equal. Otherwise return False

## 2. Key idea/pattern.

I created two lists to store the leaf node sequences of both trees. I used a recursive function, and as long as a node is not None, if the node is a leaf, I appended its value to the list. I called the function for the left and right nodes in order. Outside the function, I called the function twice by passing each root and its list as parameters. Then I returned whether the two lists are equal.

## 3. Step-by-step approach.

1. Create two empty lists f and s to store the leaf node sequences of both trees.
2. Create a recursive function dfs that takes root and x as parameters.
3. If the node is not None, check if both its left and right nodes are None. If so, append the value of the node to x.
4. Call the function for both the left and right nodes.
5. Call the function by passing root1 and f, then root2 and s.
6. Return f==s

## 4. Walkthrough.

root1 = [1,2,3], root2 = [1,3,2]

F=[]

S=[]

| current | func | f | s |
|---|---|---|---|
| 1 | dfs(2,f), dfs(3,f) | - | - |
| 2 | - | 2 | - |
| 3 | - | 2,3 | - |
| | | | |
| 1 | Dfs(3,s), dfs(2,s) | - | |
| 3 | - | - | 3 |
| 2 | - | - | 3,2 |

## 5. Complexity.

Time: O(n+m) -  where n and m are the number of nodes in each tree. I visited every node in each tree ones.

Space: O(n+m) - I created two lists to store the leaf node values of both trees, which take O(n+m) space in the worst case. I also used a recursive function and it takes O(max(h1,h2)).

## 6. Edge cases.

If the trees have different structures but the same leaf node sequences, return True.

If the leaf node values are the same but their order is different, return False.

## 7. Attempts and mistakes.

On my first attemp, I used a recursive function that takes both root1 and root2 as parameters and traversed both trees at the same time. They may have different structures, so I checked if both nodes exist or if one node exist. This made my code longer and more complicated.
