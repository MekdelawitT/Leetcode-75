# 216. Combination Sum III — Medium — Backtracking

## Accepted code (language: Python)

```python
class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        ans=[]
        path=[]
        def backtrack(start,count):
            if count==k:
                if sum(path)==n:
                    ans.append(path[:])
                    return
                return

            for i in range(start,10):
                if sum(path)+i>n:
                    break
                path.append(i)
                backtrack(i+1,count+1)
                path.pop()
        backtrack(1,0)
        return ans
```

## Proof:

<img width="664" height="375" alt="image" src="https://github.com/user-attachments/assets/95024471-16fe-4306-991e-13e62b72bc51" />


### 1. Problem in my own words.

Given two integers k and n, return all combinations of k numbers from 1 to 9 whose sum given n.

### 2. Key idea/pattern.

I created two empty lists ans and path. Then I used a recursive function which takes start and count as parameters. I iterated through a loop starting from start upto 9 and at each iteration I checked if adding the current number to the sum of the elements in path exceeds n, if so I broke out of the loop.

Otherwise I appended the number to path and called the function by passing i+1 and count+1. After the function call, I popped the last element from path.

Each time count is equal to k, I checked if the sum of the elements in path is equal to n. If so, I appended path to ans.

### 3. Step-by-step approach.

1. Create two empty lists ans and path.

2. Create a recursive function backtrack that takes start and count as parameters.

3. If count is equal to k, check if sum(path) is equal to n. If so append path[:] to ans and return. Otherwise return.

4. Loop from start upto 9.

5. If sum(path)+i exceeds n, break the loop.

6. Append i onto path and call the function by passing i+1 and count+1.

7. After the function call, pop the last element from path.

8. Outside the function call the function by passing 1 and 0.

9. Return ans.

### 4. Walkthrough.

`k=3, n=9`

`ans=[]`

`path=[]`

1. path=[1,2,6], sum(path)=9, append [1,2,6] to ans.

2. path=[1,3,5], sum(path)=9, append [1,3,5] to ans.

3. path=[2,3,4], sum(path)=9, append [2,3,4] to ans.

Return `[[1,2,6],[1,3,5],[2,3,4]]`.

### 5. Complexity.

**Time: O(k × 2⁹)** - Each of the 9 numbers can either be included or not. I also calculated the sum of the elements in path which takes O(k) time at worst.

**Space: O(k + m*k)** - Where m is the number of valid combinations. I created a list path and used a recursive function which take O(k) space. I also created a list ans which takes O(n*m) space.

### 6. Edge cases.

- If there is no combination of k numbers whose sum is equal to n, return an empty list.

### 7. Attempts and mistakes.

I watched a YouTube video and understood how I could approach this problem by thinking of it as a tree.
