# 700. Search in a Binary Search Tree — Easy — Binary Search Tree

## Accepted code (language: Python)

```python
class Solution(object):
    def searchBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        while root:
            if root.val>val:
                root=root.left
            elif root.val==val:
                return root
            else:
                root=root.right
        return None
```

## Proof:

![Uploading image.png…]()

### 1. Problem in my own words.

Given a binary search tree and a value, return the subtree whose root node has a value equal to val.

### 2. Key idea/pattern.

Since it is a binary search tree, the values of the nodes on the left side of a node are less than the value of the nodes on the right side.

So as long as the root is not None I checked if the value of the root node is greater than val, if so I assigned the left node to root since if val exists it will be on the left side of the root node. If the value of the root node is equal to val I returned root. Otherwise I assigned the right node to root.

### 3. Step-by-step approach.

1. As long as the root is not None, check if the value of the root node is greater than val.
2. If so, assign root.left to root.
3. If not check if the value of the root node is equal to val, if so return root.
4. Otherwise assign root.right to root.
5. After the while loop return None.

### 4. Walkthrough.

root = [4,2,7,1,3], val = 2

| root | val | Root after iteration |
|---|---|---|
| 4 | 2 | 2 |
| 2 | 2 | - |

### 5. Complexity.

**Time: O(h)** - I visited the nodes in one side of the tree.

**Space: O(1)** -I used the given root variable only.

### 6. Edge cases.

- If the value doesn't exist in the tree, return None.
- If the value of the root node is equal to val, return the whole tree.

### 7. Attempts and mistakes.

No significant attempts and mistakes.
