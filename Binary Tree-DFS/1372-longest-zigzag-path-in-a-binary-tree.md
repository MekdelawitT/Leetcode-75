
# 1372. Longest ZigZag Path in a Binary Tree — Medium — Binary Tree-DFS

## Accepted code (language: Python)

```python
class Solution(object):
    def longestZigZag(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.max=0
        def zigzag(node,direction,count):
            if node:
                if direction=="left":
                    zigzag(node.left,"right",count+1)
                    zigzag(node.right,"left",1)
                else:
                    zigzag(node.right,"left",count+1)
                    zigzag(node.left,"right",1)

            else:
                self.max=max(self.max,count-1)
        zigzag(root, "right", 0)
        return self.max
```

## Proof:

<img width="677" height="368" alt="image" src="https://github.com/user-attachments/assets/b112e8dd-3eba-44aa-983f-89acfac7b913" />



### 1. Problem in my own words.

Given a binary tree, return the length of the longest ZigZag path. A zigzag path is a path where we change the directions (left or right) continously.

### 2. Key idea/pattern.

I created a self.max variable to store the length of the longest ZigZag path. Then I used a recursive function which took as inputs a node, a direction (left or right) and a count.

As long as the node is not None, I first checked whether the direction was left. For this case, I made two function calls – one for the left child (with direction changed to right and count increased by 1) and another for the right child (with direction changed to left and count reset to 1 to begin a new ZigZag path).

I did the same when the direction is right but in the opposite direction. Finally, if the node was None and self.max was smaller than count-1, I re-assigned self.max to be count-1.

### 3. Step-by-step approach.

1. Create a variable self.max and initialize it to 0.
2. Create a recursive function zigzag that takes node, direction and count as parameters.
3. If the node is not None, check if direction is left.
4. If so, call the function for the left node by changing direction to right and increasing count by 1.
5. Call the function for the right node by passing left and 1 as parameters for direction and count respectively.
6. If direction is right, do the same for both nodes but in the opposite direction.
7. If the node is None and count-1 is greater than self.max, update self.max to the value.
8. Outside the function, call the function by passing root, right and 0.
9. Return self.max.

### 4. Walkthrough.

root = [1,1,1,null,1,null,null,1,1,null,1]

Self.max=0

| Node | count | direction | self.max |
|---|---|---|---|
| 1 | 0 | right | 0 |
| 1 | 1 | left | 1 |
| 1 | 1 | right | 1 |
| 1 | 2 | left | 1 |
| 1 | 3 | right | 1 |
| 1 | 4 | left | 4 |
| 1 | 1 | left | 4 |

Return self.max

### 5. Complexity.

**Time: O(n)** - I visited each node once. The if condition take a constant time.

**Space: O(h)** -I created a few variables – self.max, direction, count. I used a recursive function which takes O(h) space where h is the height of the tree.

### 6. Edge cases.

- If the tree has only one node, return 0.
- If the longest ZigZag path doesn't start from the root, the code still works since I start a new path by setting count to 1.

### 7. Attempts and mistakes.

On my first attempt, I used two recursive functions. I used one to traverse the tree and the other to find the length of the longest ZigZag path starting from each node. However, I was visiting the same nodes multiple times which resulted in a Time Limit Exceeded error.

At last, I took a look at the hint and realized that I could continue the current ZigZag path and start a new path within the same recursive function.
