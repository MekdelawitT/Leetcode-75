# 1466. Reorder Routes to Make All Paths Lead to the City Zero — Medium — Graphs - DFS

## Accepted code (language: Python)

```python
class Solution(object):
    def minReorder(self, n, connections):
        """
        :type n: int
        :type connections: List[List[int]]
        :rtype: int
        """
        s={0}
        self.ans=0
        dic={}
        for i in range(n):
            dic[i]=[]

        for i in range(len(connections)):
            dic[connections[i][0]].append(i)
            dic[connections[i][1]].append(i)

        def dfs(current):
            for i in dic[current]:
                if connections[i][0] in s and connections[i][1] in s:
                    continue
                if connections[i][1] in s:
                    s.add(connections[i][0])
                    dfs(connections[i][0])
                elif connections[i][0] in s:
                    self.ans+=1
                    s.add(connections[i][1])
                    dfs(connections[i][1])

        dfs(0)
        return self.ans
```

## Proof:

![Uploading image.png…]()

### 1. Problem in my own words.

Given n number of cities and a list of connections, return the minimum number of roads whose directions have to be changed so that we can reach city 0 from every city.

### 2. Key idea/pattern.

I created a set s to store the cities I visited and initialized it with 0. I also created a variable self.ans to count the number of roads whose directions have to be changed. Then I created a dictionary with the city numbers as keys and an empty list as a value for each city. I iterated through connections and appended the index of each connection onto the lists of both cities that are connected.

Then i used a recursive function which takes the current city number as a parameter. I iterated through the indices stored in the dictionary for the city and if both cities already exist in the set I skipped that iteration.

If the second city exists in the set, I added the first city to the set and called the function by passing the first city number. But if the first city exists in the set I incremented self.ans by 1 since we need to change the direction of the road for the second city to reach the first city. I then added the second city to the set and called the function by passing the second city number.

### 3. Step-by-step approach.

1. Create a set s and initialize it with 0.
2. Create a variable self.ans and initialize it to 0.
3. Create an empty dictionary dic.
4. Iterate through a loop for the number of cities and for each i assign an empty list to dic[i].
5. Iterate through a loop for the length of connections.
6. At each iteration append i to both dic[connections[i][0]] and dic[connections[i][1]].
7. Create a recursive function dfs that takes current as a parameter.
8. Iterate through dic[current].
9. Check if both connections[i][0] and connections[i][1] exist in the set, if so skip that iteration.
10. If connections[i][1] exists in the set, add connections[i][0] to the set and call the function by passing connections[i][0].
11. If connections[i][0] exists in the set, increment self.ans by 1 and add connections[i][1] to the set.
12. Call the function by passing connections[i][1].
13. Outside the function call the function by passing 0.
14. Return self.ans.

### 4. Walkthrough.

n = 6, connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]

s={0}

self.ans=0

dic={0:[0,3], 1:[0,1], 2:[2], 3:[1,2], 4:[3,4], 5:[4]}

1. [0,1], 0 exists in the set so self.ans=1, s={0,1}, call dfs(1).
2. [1,3], self.ans=2, s={0,1,3}, call dfs(3).
3. [2,3], 3 exists in the set so s={0,1,3,2}, call dfs(2).
4. [4,0], s={0,1,3,2,4}, call dfs(4).
5. [4,5], self.ans=3, s={0,1,3,2,4,5}, call dfs(5).

### 5. Complexity.

**Time: O(n)** - Setting up the dictionary takes O(n) time. Iterating through the lists in the recursive function also takes O(2(n-1)) time since I checked each connection twice. So the overall time complexity becomes O(n).

**Space: O(n)** - I created a set and a dictionary which takes O(n) space. I also used a recursive function which takes O(n) space at worst

### 6. Edge cases.

- If we can already reach city 0 from all the cities, return 0.

### 7. Attempts and mistakes.

On my first attempt, I created a set and initialized it with 0. Then I iterated through connections and if the second city existed in the set I added the first city to the set. If the first city existed in the set I incremented ans by 1 and added the second city to the set.

However I didn't consider the case where neither of the cities exist in the set at the time of the iteration. At last, I watched a YouTube video and realized that I could store the indices of the connections for each city in a dictionary and use DFS starting from city 0.
