# 199. Binary Tree Right Side View — Medium — Binary Tree-BFS

## Accepted code (language: Python)

```python
from collections import deque

class Solution(object):
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        ans=[]
        if not root:
            return ans

        q=deque()
        q.append(root)
        while q:
            for i in range(len(q)):
                current=q.popleft()
                if i==0:
                    ans.append(current.val)
                if current.right:
                    q.append(current.right)
                if current.left:
                    q.append(current.left)
        return ans
```

## Proof:

### 1. Problem in my own words.

Given a binary tree, return the values of the nodes that we can see from the right side of the tree starting from the root.

### 2. Key idea/pattern.

I need to get the right most node of each level of the tree. So I created a queue and appended the root node. Then as long as the queue is not empty I iterated through a loop for the length of the queue. At each iteration i popped the first node in the queue and if it is the first iteration, I appended the value of the node onto ans. I then appended the right and left nodes of the current node respectively if they exist. The reason i appended the right node first is so that it can be the first node to be popped and appended to ans.

### 3. Step-by-step approach.

1. Create an empty list ans.
2. If the root is None return ans.
3. Create a queue and append the root node onto it.
4. As long as the queue is not empty, iterate through a loop for the length of the queue.
5. Pop the first node in the queue and assign it to a variable current.
6. If i is equal to 0 append the value of current onto ans.
7. Check if the current node has a right node, if so append it to the queue.
8. Check if the current node has a left node, if so append it to the queue.
9. after the loop, Return ans.

### 4. Walkthrough.

root = [1,2,3,null,5,null,4]

ans=[]

Queue=[1]

| i | current | queue | ans |
|---|---|---|---|
| 0 | 1 | [3,2] | [1] |
| 0 | 3 | [2,4] | [1,3] |
| 1 | 2 | [4,5] | [1,3] |
| 0 | 4 | [5] | [1,3,4] |
| 1 | 5 | [] | [1,3,4] |

### 5. Complexity.

**Time: O(n)** - I visited each node once. Appending and popping from the queue take a constant time.

**Space: O(n)** -I created a queue which takes O(n) at worst. I also created a list ans which takes O(h).

### 6. Edge cases.

- If the tree is empty, return an empty list.
- If the tree has only left or only right nodes, return the values of all the nodes.

### 7. Attempts and mistakes.

On my first attmpet, I used a recursive function and a set to check if the level number already exist in the set. If not I appended the value of the node to ans and added the level number to the set. Then I realized since i was calling the function for the right node first, I could just use a variable self.max instead to storethe maximum level number so far.

It worked well, but I was expected to use BFS so I changed my approach and used a queue.
