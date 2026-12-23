# 104. Maximum Depth of Binary Tree    Easy   Binary Tree-DFS

Accepted code (language: Python 3)

```python
class Solution(object):
    def maxDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.maxx=0
        def dfs(root,count):
            if root:
                dfs(root.left,count+1)
                dfs(root.right,count+1)
            else:
                self.maxx=max(count,self.maxx)

        count=0
        dfs(root,count)
        return self.maxx
```

**Proof:**
<img width="665" height="365" alt="image" src="https://github.com/user-attachments/assets/587eaefa-784f-4d65-b4f6-45d16df78034" />


## 1. Problem in my own words.

Given a binary tree, return its maximum depth. Depth means the number of nodes from a root to any of the leaves.

## 2. Key idea/pattern.

I used a recursive function and as long as a node is not none I called the function for both the left and right nodes of that node, while counting the number of nodes and when i reached a leaf node,  If the previous maximum was lessthan the current count, I updated the maximum to the value.

## 3. Step-by-step approach.

1. Create a variable self.maxx and initialize it to 0.
2. Create a recursive function dfs that takes root and count as parameters.
3. If the node is not None, call the function for both its left and right nodes and increas count by 1.
4. If the node is None, if count exceed self.maxx, update self.maxx to the value.
5.Call the function by passing root and 0.
6. Return self.maxx.

## 4. Walkthrough.

root = [3,9,20,null,null,15,7]

| current | count | func | Self.max |
|---|---|---|---|
| 3 | 0 | dfs(9,2), dfs(20,1) | 0 |
| 9 | 1 | Dfs(None,2) dfs(None,2) | 0 |
| None | 2 | - | 2 |
| None | 2 | - | 2 |
| 20 | 1 | Dfs(15,2), dfs(7,2) | 2 |
| 15 | 2 | Dfs(None,3) dfs(None,3) | 2 |
| None | 3 | - | 3 |
| None | 3 | - | 3 |
| 7 | 2 | Dfs(None,3) dfs(None,3) | 3 |
| None | 3 | - | 3 |
| None | 3 | - | 3 |

## 5. Complexity.

Time: O(n) - I visited each node once

Space: O(h) - I created a few variables which takes O(1). But since i was using a recursive function the space becomes O(h), where x is the height of the tree.

## 6. Edge cases.

If the tree is empty, return 0.

If the tree has only left or right nodes, return the total number of nodes.

## 7. Attempts and mistakes.

No significant attempts and mistakes
