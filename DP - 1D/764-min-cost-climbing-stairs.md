# 746. Min Cost Climbing Stairs Easy  DP - 1D

## Accepted code (language: Python)

```python
class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        dic={0:cost[0],1:cost[1]}
        def dp(n,cost):
            if n in dic:
                return dic[n]
            x=min(dp(n-1,cost),dp(n-2,cost))
            if n==len(cost):
                return x
            dic[n]=x+cost[n]
            return dic[n]

        return dp(len(cost),cost)
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a list containing the cost of each step, return the minimum cost needed to reach the top of the stairs. We can either climb one or two steps at a time.

### 2. Key idea/pattern.

Since I can either climb one or two steps at a time, inorder to reach a particular step I should either come from the previous step or the one before it.

So I thought of getting the minimum of the costs of reaching the previous two steps and adding the cost of the current step to it. I also created a dictionary to store the minimum cost calculated for each step so that I wouldn't have to calculate the same value again.

### 3. Step-by-step approach.

1. Create a dictionary dic and initialize it with {0:cost[0],1:cost[1]}.

2. Create a recursive function dp that takes n and cost as parameters.

3. If n exists in the dictionary, return dic[n].

4. Assign the minimum of dp(n-1,cost) and dp(n-2,cost) to x.

5. If n is equal to the length of cost, return x.

6. Otherwise assign x+cost[n] to dic[n] and return dic[n].

7. Outside the function return dp(len(cost),cost).

### 4. Walkthrough.

`cost = [10,15,20]`

`dic={0:10,1:15}`

1. dp(2,cost), x=min(15,10)=10, dic[2]=10+20=30.

2. dp(3,cost), x=min(30,15)=15.

Since n is equal to the length of cost, return 15.

### 5. Complexity.

**Time: O(n)** - I calculated the minimum cost for each step once since I stored the values in a dictionary.

**Space: O(n)** - I created a dictionary which takes O(n) space. I also used a recursive function which takes O(n) space at worst.

### 6. Edge cases.

- If the length of cost is 2, return the minimum of the two elements.

### 7. Attempts and mistakes.

On my first attempt, I initialized the dictionary with {0:0,1:0} since I was considering the values in the dictionary as the minimum cost to reach each step. But then I realized that I have to include the costs of the current steps.
