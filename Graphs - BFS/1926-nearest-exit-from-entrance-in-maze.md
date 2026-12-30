# 1926. Nearest Exit from Entrance in Maze — Medium — Graphs - BFS

## Accepted code (language: Python)

```python
from collections import deque

class Solution(object):
    def nearestExit(self, maze, entrance):
        """
        :type maze: List[List[str]]
        :type entrance: List[int]
        :rtype: int
        """
        x=len(maze[0])
        y=len(maze)
        s=set()
        s.add((entrance[0],entrance[1]))
        q=deque([entrance])
        count=0

        while q:
            for i in range(len(q)):
                current=q.popleft()

                if current!=entrance:
                    if current[0]==0 or current[0]==y-1 or current[1]==0 or current[1]==x-1:
                        return count

                if current[0]>0:
                    if maze[current[0]-1][current[1]]==".":
                        if (current[0]-1,current[1]) not in s:
                            s.add((current[0]-1,current[1]))
                            q.append([current[0]-1,current[1]])

                if current[0]<y-1:
                    if maze[current[0]+1][current[1]]==".":
                        if (current[0]+1,current[1]) not in s:
                            s.add((current[0]+1,current[1]))
                            q.append([current[0]+1,current[1]])

                if current[1]>0:
                    if maze[current[0]][current[1]-1]==".":
                        if (current[0],current[1]-1) not in s:
                            s.add((current[0],current[1]-1))
                            q.append([current[0],current[1]-1])

                if current[1]<x-1:
                    if maze[current[0]][current[1]+1]==".":
                        if (current[0],current[1]+1) not in s:
                            s.add((current[0],current[1]+1))
                            q.append([current[0],current[1]+1])

            count+=1

        return -1
```

## Proof:

<img width="659" height="361" alt="image" src="https://github.com/user-attachments/assets/b7530c75-4926-492d-9091-b00089950fc6" />

### 1. Problem in my own words.

Given a maze and an entrance, return the minimum number of steps needed to reach an exit starting from the entrance. If there is no way return -1.

### 2. Key idea/pattern.

I created a set to store the positions I visited and a queue and added the position of the entrance to both. I also created a variable count to count the number of steps taken.

Then, as long as the queue is not empty, I iterated through a loop for the length of the queue. At each iteration, I popped the first element in the queue and checked if it is not the entrance and if it is either on the first or last row or column. If so, I returned count.

Otherwise, I checked if i can move up, down, left or right from that position. If so, and if the position doesn't already exist in the set, I added it to the set and appended it to the queue.

After the for loop, I incremented count by 1.

### 3. Step-by-step approach.

1. Create two variables x and y to store the number of columns and rows respectively.
2. Create a set s and a queue q and add the position of the entrance to both.
3. Create a variable count and initialize it to 0.
4. As long as the queue is not empty iterate through a loop for the length of the queue.
5. At each iteration pop the first element in the queue and assign it to current.
6. If current is not equal to entrance, check if it is on the first or last row or column. If so return count.
7. Check if there is a position above current and if its value is equal to ".".
8. If so and if the position doesn't exist in the set add it to the set and append it to the queue.
9. Do the same for the positions below, to the left and right of current.
10. After the for loop increment count by 1.
11. Outside the while loop return -1.

### 4. Walkthrough.

maze = [["+","+","+"],[".",".","."],["+","+","+"]], entrance = [1,0]

q=[[1,0]]

s={(1,0)}

count=0

1. current=[1,0], q=[[1,1]], count=1.
2. current=[1,1], [1,0] already exists in the set; append [1,2] to the queue. count=2.
3. current=[1,2], since it is on the last column return count.

### 5. Complexity.

**Time: O(m*n)** - Where m and n are the number of rows and columns respectively. I may visit all the positions in the maze.

**Space: O(mn)** - I created a set and a queue which take O(mn) space at worst.

### 6. Edge cases.

- If the entrance is on the first or last row or column, I already considered this by checking if current is not equal to entrance.
- If I can't reach any of the exits, return -1.

### 7. Attempts and mistakes.

On my first attempt, I created an empty list exits and iterated through the first and last rows and columns of the maze and appended the positions whose values were equal to "." to the list. But my problem was how to get to each of the exits starting from the entrance and find the minimum number of steps taken.

Then i watched a YouTube video and realized that I could start from the entrance and use BFS to check where I can move to from each position
