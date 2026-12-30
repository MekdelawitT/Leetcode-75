# 994. Rotting Oranges — Medium — Graphs - BFS

## Accepted code (language: Python)

```python
from collections import deque

class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        s=set()
        q=deque()
        count=0
        x=len(grid[0])
        y=len(grid)

        for i in range(y):
            for j in range(x):
                if grid[i][j]==2:
                    q.append([i,j])
                elif grid[i][j]==1:
                    s.add((i,j))

        while q:
            if not s:
                return count

            for i in range(len(q)):
                current=q.popleft()

                if (current[0]-1,current[1]) in s:
                    s.remove((current[0]-1,current[1]))
                    q.append([current[0]-1,current[1]])

                if (current[0]+1,current[1]) in s:
                    s.remove((current[0]+1,current[1]))
                    q.append([current[0]+1,current[1]])

                if (current[0],current[1]-1) in s:
                    s.remove((current[0],current[1]-1))
                    q.append([current[0],current[1]-1])

                if (current[0],current[1]+1) in s:
                    s.remove((current[0],current[1]+1))
                    q.append([current[0],current[1]+1])

            count+=1

        if s:
            return -1
        return count
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a grid where 1 and 2 represent fresh and rotten oranges respectively, find how many minutes it will take for all the fresh oranges to rot. If not possible return -1

### 2. Key idea/pattern.

I iterated through the grid and for each 1 encountered I added its position to a set and for each 2 I appended its position onto a queue.

Then while there is an element in the queue, if the length of the set is 0 return count. Otherwise, I popped the first element from the queue and checked if any of the 4 positions around it exist in the set. If so, I removed the position from the set and appended it onto the queue since the orange at that position will also rot.

I did this for the initial length of the queue and incremented count by 1.

### 3. Step-by-step approach.

1. Create an empty set s and an empty queue q.
2. Initialize count to 0 and x and y to the number of columns and rows respectively.
3. Iterate through the grid and add the positions of the fresh oranges to s and the rotten ones to q.
4. While there is an element in q, if the length of s is 0 return count.
5. Iterate through the length of q.
6. At each iteration pop the first element from q and assign it to current.
7. If the position above current exists in s, remove it from s and append it onto q.
8. Do the same for the remaining 3 positions.
9. After the loop, increment count by 1.
10. If there are still elements left in s return -1 else return count

### 4. Walkthrough.

grid = [[2,1,1],[1,1,0],[0,1,1]]

q=[[0,0]], count=0

1. q=[[1,0],[0,1]], count=1
2. q=[[1,1],[0,2]], count=2
3. q=[[2,1]], count=3
4. q=[[2,2]], count=4

Return 4

### 5. Complexity.

**Time: O(m*n)** - I iterated through the grid once to get the positions of the oranges.

**Space: O(m*n)** - where m and n are the number of rows and columns respectively. I created a set and a queue where I placed the positions of the oranges.

### 6. Edge cases.

- If there are no rotten oranges but there are fresh ones, the queue will be empty so return -1.
- If there are no oranges at all, return 0.

### 7. Attempts and mistakes.

I watched a YouTube video and realized that I could append the positions of all the rotten oranges to the queue since they will affect the fresh oranges around them.
