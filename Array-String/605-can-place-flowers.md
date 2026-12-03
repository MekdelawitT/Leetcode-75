# 605. Can Place Flowers  Easy   Array / String

Accepted code (language: Python 3)

```python
class Solution(object): 

    def canPlaceFlowers(self, flowerbed, n): 

        """ 

        :type flowerbed: List[int] 

        :type n: int 

        :rtype: bool 

        """ 

 

        for i in range(len(flowerbed)): 

            if n==0: 

                break 

            if flowerbed[i]==0: 

                if i!=0 and flowerbed[i-1]!=0: 

                    continue 

                if i<len(flowerbed)-1 and flowerbed[i+1]!=0: 

                    continue 

                n-=1 

                flowerbed[i]=1 

             

 

        if n==0: 

            return True 

        return False 

```

## Proof:
<img width="682" height="446" alt="image" src="https://github.com/user-attachments/assets/5bdd72bf-8ad8-4dcc-b8b0-033d3940f4d2" />


### 1. Problem in my own words.

Given an array flowerbed containing 0's and 1's, and given an integer n,  return True if n flowers can be planted in the flower bed considering the fact that no two flowers can be planted adjacently.

### 2. Key idea/pattern.

I used array traversal and greedy approach. For each empty bed, I need to check whether the previous and the next beds are empty. If they are empty or they dont exist, I can plant a flower there, otherwise, I cant since adjacent beds cannot both have flowers  

### 3. Step-by-step approach.

1. loop through the flowerbed array 

2. Check if the integer n becomes 0 is its is 0, break the loop since we have already planted n flowers. 

3. check if flowerbed[i] is empty, if not continue to the next beds. 

4. Check if i is not 0 and the previous flowerbed has flowers, if so continue,  

4. otherwise check if i is lessthan the last index and the next flower bed has a flower. if so, continue 

5.  if both cases are not satisfied, we can plant flowers in that bed so decrement n by 1 and set flowerbed[i]=1 

6. After the loop if n==0, return True else return False 

### 4. Walkthrough.

flowerbed = [1,0,0,0,1], n = 1 

| i | flowerbed[i] | n | flowerbed[i-1] | flowerbed[i+1] | New flowerbed[i] |
|---|---|---|---|---|---|
| 0 | 1 | 1 | Doesnot exist | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 | 0 |
| 2 | 0 | 1 | 0 | 0 | 1 |
| 3 | 0 - break | | | | |

n==0, therefore return True 

### 5. Complexity.

Time: O(n) - I iterate through the loop once each iteration performs a constant number of checks. 

Space: O(1): I didnt create an additional variable, i just modified the flower beds in place . 

### 6. Edge cases.

If n becomes 0 before the loop finishes, it means we have already planted the required amount so we should break the loop.  

We should check whether the element is the first element or the last element since it wont have a previous and next element respectively. 

### 7. Attempts and mistakes

My first version checked only the next element not the previous element so it failed.  

My next attempt didnot modify the flowerbeds array after planting a flower so the next iterations didnot consider the modified planted flowers so it failed. 

My third attempt didnt check if n==0 at the beginning of the loop so it kept decrementing n even after planting the required amount, so it failed
