# 841. Keys and Rooms — Medium — Graphs - DFS

## Accepted code (language: Python3)

```python
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        s=set()
    
        def dfs(i):
            if i in s:
                return
            s.add(i)
            for j in rooms[i]:
                dfs(j)

        dfs(0)
        return len(s)==len(rooms)
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a list of rooms where each room contains keys to another rooms, return True if we can visit all the rooms. Otherwise return False.

### 2. Key idea/pattern.

I created a set s to store the room numbers of the rooms I visited. Then i used a recursive function which takes the room number as a parameter. I first checked if the room number already exists in the set, if so I returned since it means I have already visited that room. Otherwise I added the room number to the set.

I then iterated through the keys found in that particular room and called the function by giving each key as a parameter. Outside the function, I called the function and returned whether the length of the rooms equals the length of the set, because this implies that I have visited every room or not.

### 3. Step-by-step approach.

1. Create an empty set s.
2. Create a recursive function dfs that takes i as a parameter.
3. Check if i already exists in the set, if so return.
4. Add i to the set.
5. Iterate through rooms[i] and call the function by passing j.
6. Outside the function call the function by passing 0.
7. Return len(s)==len(rooms).

### 4. Walkthrough.

rooms = [[1],[2],[3],[]]

Set={}

1. room 0 – s={0} , call dfs(1)
2. room 1, s={0,1}, call dfs(2).
3. room 2, s={0,1,2}, call dfs(3).
4. room 3, s={0,1,2,3}.

### 5. Complexity.

**Time: O(n+m)** - Where n is the number of rooms and m is the total number of keys. I iterated through each rooms and the keys inside it.

**Space: O(n)** - I created a set which takes O(n) space. I also used a recursive function which takes O(n) space at worst

### 6. Edge cases.

- If there is only one room, return True.
- If I encounter a key to a room I have already visited, I already considered this by checking if the room number exists in the set.

### 7. Attempts and mistakes.

On my first attempt, I used BFS and created a queue and a set and initialized both with 0. As long as the queue is not empty I popped the first room number in the queue and iterated through the keys in that room. If the key didn't exist in the set, I added it to the set and appended it to the queue. It worked but since the question has to be done using DFS, I switched to this approach.
