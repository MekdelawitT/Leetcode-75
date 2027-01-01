# 2462. Total Cost to Hire K Workers — Medium — Heap/Priority Queue

## Accepted code (language: Python)

```python
import heapq

class Solution(object):
    def totalCost(self, costs, k, candidates):
        """
        :type costs: List[int]
        :type k: int
        :type candidates: int
        :rtype: int
        """
        q=[]
        left=0
        right=len(costs)-1
        summ=0

        for i in range(candidates):
            if left<=right:
                heapq.heappush(q,[costs[left],left])
                left+=1

            if left<=right:
                heapq.heappush(q,[costs[right],right])
                right-=1

        for i in range(k):
            current=heapq.heappop(q)
            summ+=current[0]

            if left<=right:
                if current[1]<left:
                    heapq.heappush(q,[costs[left],left])
                    left+=1
                else:
                    heapq.heappush(q,[costs[right],right])
                    right-=1

        return summ
```

## Proof:

<img width="662" height="361" alt="image" src="https://github.com/user-attachments/assets/d53699a6-9afc-414d-92f8-504194ce09af" />


### 1. Problem in my own words.

Given a list of the costs of hiring each worker, return the total cost of hiring k workers. Each time we hire a worker we have to choose the one with the minimum cost from the first and last candidates number of workers.

### 2. Key idea/pattern.

I created two variables left and right and initialized them to the first and last indices of costs respectively. I then iterated through a loop candidates number of times and at each iteration I pushed the cost of the worker and its index together as a list onto the heap from both sides. The reason i included the index is since if two workers have the same cost I need to hire the one with the smaller index.

I then iterated through a loop k times and at each iteration I popped the root of the heap and added its cost to summ. If the index of the element popped is less than left, it means I removed an element from the left side so I pushed the next element from the left side onto the heap and incremented left by 1. Otherwise I did the same for the right side but decremented right by 1.

### 3. Step-by-step approach.

1. Create an empty list q.
2. Create two variables left and right and assign the first and last indices of costs respectively.
3. Initialize a variable summ to 0.
4. Loop for the number of candidates.
   - If left is less than or equal to right, push the element at index left together with its index onto the heap and increment left by 1.
   - Do the same for right but decrement right by 1.
5. Iterate through a loop k times.
6. At each iteration pop the root of the heap and assign it to current.
7. Add current[0] to summ.
8. If left is less than or equal to right, check if current[1] is less than left.
9. If so, push [costs[left],left] onto the heap and increment left by 1.
10. If not, do the same for right but decrement right by 1.
11. After the loop return summ

### 4. Walkthrough.

costs = [1,2,4,1], k = 3, candidates = 3

After the first loop,

q=[[1,0],[1,3],[2,1],[4,2]]

left=2, right=1, summ=0

1. i=0, current=[1,0], summ=1
2. i=1, current=[1,3], summ=2
3. i=2, current=[2,1], summ=4

### 5. Complexity.

**Time: O((n+m)logn)** -where n is the number of candidates and m is the number of workers to be hired.

**Space: O(n)** - I created a priority queue q

### 6. Edge cases.

- If two workers have the same cost, the solution still works since it placed both the cost and the index together as a list.

### 7. Attempts and mistakes.

I watched a YouTube video to understand how to approach this question.
