# 236. Lowest Common Ancestor of a Binary Tree — Medium — Binary Tree-DFS

## Accepted code (language: Python)

```python
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """
        stack=[]
        self.find=0
        self.ans=0
        def dfs(root,p,q):
            if root:
                added=False
                
                if (root.left or root.right) and self.find==0:
                    stack.append(root)
                    added=True
                if p==root or q==root:
                    self.find+=1
                    if self.find==2:
                        self.ans=stack[-1]
                        return True
                 
                if dfs(root.left,p,q):
                    return True
                if dfs(root.right,p,q):
                    return True
                if added:
                    stack.pop()
                
            else:
                return False
        dfs(root,p,q)
        return self.ans
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a binary tree and two nodes p and q, return the lowest common ancestor of the two nodes.

### 2. Key idea/pattern.

I created a stack to store the ancestors of the nodes, a self.find variable to count how many of the two nodes I have encountered and a self.ans variable to store the lowest common ancestor.

Then I used a recursive function and as long as the node is not None, I checked if the node has a left or right node and if self.find is equal to 0. If so, I appended the node to the stack and changed the value of added to True. I then checked if the current node is equal to either p or q. If so, I incremented self.find by 1. Once I encountered one of the nodes, I stopped adding nodes to the stack. If self.find is equal to 2, I assigned the last node in the stack to self.ans and returned True.

### 3. Step-by-step approach.

1. Create an empty stack.
2. Create two variables self.find and self.ans and initialize them to 0.
3. Create a recursive function dfs that takes root, p and q as parameters.
4. If the node is not None, create a variable added and initialize it to False.
5. Check if the current node has a left or right node and if self.find is equal to 0.
6. If so, append the current node to the stack and change the value of added to True.
7. Check if the current node is equal to either p or q. If so, increment self.find by 1.
8. If self.find is equal to 2, assign the last node in the stack to self.ans and return True.
9. Call the function for the left node by passing p and q. If it returns True, return True.
10. Do the same for the right node.
11. If added is True, pop the last node from the stack.
12. If the node is None, return False.
13. Outside the function, call the function by passing root, p and q.
14. Return self.ans.

### 4. Walkthrough.

root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1

stack=[]

self.find=0

self.ans=0

| Current | stack | added | self.find | self.ans |
|---|---|---|---|---|
| 3 | [3] | True | 0 | 0 |
| 5 | [3,5] | True | 1 | 0 |
| 6 | [3,5] | False | 1 | 0 |
| 2 | [3,5] | False | 1 | 0 |
| 7 | [3,5] | False | 1 | 0 |
| 4 | [3,5] | False | 1 | 0 |
| 1 | [3] | False | 2 | 3 |

Return self.ans

### 5. Complexity.

**Time: O(n)** - I visited each node at most once. The if condition and appending and popping take a constant time on average.

**Space: O(h)** - I created a few variables – self.find, self.ans, added. I used a recursive function which takes O(h) space where h is the height of the tree. The stack used to store the ancestors also takes O(h) space in the worst case.

### 6. Edge cases.

- If one of the nodes is an ancestor of the other, return that node.

### 7. Attempts and mistakes.

On my first attempt, I used return after finding both nodes. However, this only stopped the current function call and I was still visiting the remaining nodes even after finding the answer.
