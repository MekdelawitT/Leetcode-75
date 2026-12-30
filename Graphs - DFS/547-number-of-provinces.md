# 547. Number of Provinces — Medium — Graphs - DFS

## Accepted code (language: Python)

```python
class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        s=set()
        self.ans=0
        def dfs(i): 
            s.add(i)
            for j in range(len(isConnected)):
                if j not in s:
                    if isConnected[i][j]==1:
                        dfs(j)

        for i in range(len(isConnected)):
            if i not in s:
                self.ans += 1
                dfs(i)
        
        return self.ans
```

## Proof:

<img width="662" height="368" alt="image" src="https://github.com/user-attachments/assets/0a913b4c-ed19-48e9-91f7-f43570310cd3" />


### 1. Problem in my own words.

Given a matrix isConnected which indicates whether two cities are directly connected or not, return the number of provinces. A province is a group of cities that are directly or indirectly connected to each other.

### 2. Key idea/pattern.

I created a set s to store the cities I visited and a variable self.ans to count the number of provinces. Then, I used a recursive function which takes the city number as a parameter. I added the city number to the set and iterated through all the cities and checked if the city is not in the set and if it is directly connected to the current city, if so I called the function by passing that city number.

Outside the function I iterated through all the cities and if the city number doesn't exist in the set I incremented self.ans by 1 and called the function by passing the city number.

### 3. Step-by-step approach.

1. Create an empty set s.
2. Create a variable self.ans and initialize it to 0.
3. Create a recursive function dfs that takes i as a parameter.
4. Add i to the set.
5. Iterate through a loop for the length of isConnected.
6. Check if j is not in the set, if so check if isConnected[i][j] is equal to 1.
7. If so call the function by passing j.
8. Outside the function iterate through a loop for the length of isConnected.
9. If i is not in the set increment self.ans by 1 and call the function by passing i.
10. Return self.ans.

### 4. Walkthrough.

isConnected = [[1,1,0],[1,1,0],[0,0,1]]

s=set()

self.ans=0

1. i=0, self.ans=1, call dfs(0).
2. s={0}, isConnected[0][1]=1, call dfs(1).
3. s={0,1}.
4. i=1, exists in the set so skip.
5. i=2, self.ans=2, call dfs(2).
6. s={0,1,2}.

### 5. Complexity.

**Time: O(n²)** - I visited all the cities and checked if each city is connected to all other cities or not.

**Space: O(n)** - I created a set which takes O(n) space. I also used a recursive function which takes O(n) space at worst

### 6. Edge cases.

- If all the cities are connected to each other, return 1.

### 7. Attempts and mistakes.

On my first attempt, I tried doing it using BFS and used a queue and a set and initialized both with 0. My problem was how to continue iterating through the remaining cities once the queue becomes empty.

Then I used DFS and I was iterating through all the cities inside the recursive function in addition to iterating through the cities that are connected to the current city. Then I moved the first loop outside the function.
