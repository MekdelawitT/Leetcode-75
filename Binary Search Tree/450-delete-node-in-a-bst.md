# 450. Delete Node in a BST — Binary Search Tree

## Accepted code (language: Python)

```python
class Solution(object):
    def deleteNode(self, root, key):
        """
        :type root: Optional[TreeNode]
        :type key: int
        :rtype: Optional[TreeNode]
        """
        current=root
        parent=None

        while current:
            if current.val>key:
                parent=current
                current=current.left

            elif current.val<key:
                parent=current
                current=current.right

            else:

                if current.right:
                    y=current.left
                    if parent==None:
                        root=current.right
                    elif parent.left==current:
                        parent.left=current.right
                    else:
                        parent.right=current.right
                    current=current.right
                    while current.left:
                        current=current.left
                    current.left=y

                else:
                    if parent==None:
                        root=current.left
                    elif parent.left==current:
                        parent.left=current.left
                    else:
                        parent.right=current.left
                    current=current.left

                break

        return root
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a binary search tree and a value, delete the node whose value is equal to the given value and return the tree.

### 2. Key idea/pattern.

I created two variables current and parent to store the current node and its parent node respectively. Since it is a binary search tree, as long as current is not None I checked if the value of the current node is greater than key, if so I assigned current to parent and current.left to current. I did the same if the value is less than key but in the opposite direction.

If the value of the current node is equal to key, I first checked if it has a right node. If so I stored the left node in a variable y and replaced the current node with its right node. Then I moved onto the left most node of the right subtree and assigned y to its left. If the current node doesn't have a right node I replaced it with its left node.

### 3. Step-by-step approach.

1. Create two variables current and parent and initialize them to root and None respectively.
2. As long as current is not None, check if the value of current is greater than key.
3. If so, assign current to parent and current.left to current.
4. If the value of current is less than key, assign current to parent and current.right to current.
5. If the value of current is equal to key, check if current has a right node.
6. If so, assign current.left to a variable y.
7. If parent is None assign current.right to root.
8. If current is the left node of parent assign current.right to parent.left. Otherwise assign current.right to parent.right.
9. Assign current.right to current.
10. As long as current has a left node, assign current.left to current. Assign y to current.left.
11. If the node to be deleted doesn't have a right node, do the same starting from step 6 but with opposite direction.
12. Return root.

### 4. Walkthrough.

root = [5,3,6,2,4,null,7], key = 3

Current=5

Parent=None

| current | parent | key | y |
|---|---|---|---|
| 5 | None | 3 | - |
| 3 | 5 | 3 | 2 |
| 4 | 5 | 3 | 2 |

### 5. Complexity.

**Time: O(h)** - I visited the node in one side of the tree.

**Space: O(1)** -I created a few variables – current,parent,key,y which takes a constant space.

### 6. Edge cases.

- If the node to be deleted is the root node, I already considered this by checking if parent is None.
- If the node to be deleted has no left or right nodes, it will be replaced by None.

### 7. Attempts and mistakes.

On my first attempt, I used a variable x to check whether the current node is the left or right node of its parent. However I didn't consider the case where the node to be deleted is the root node itself.

I also tried to get the right most node of the left subtree if the current node didn't have a right node. But since current.right is already None, I could simply replace the current node with its left node.
