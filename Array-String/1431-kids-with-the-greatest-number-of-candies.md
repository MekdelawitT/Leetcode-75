# 1431. Kids With the Greatest Number of Candies

**Difficulty:** Easy  
**Topics:** Array / String

## Accepted code (language: Python 3)

```python
class Solution(object): 

    def kidsWithCandies(self, candies, extraCandies): 

        """ 

        :type candies: List[int] 

        :type extraCandies: int 

        :rtype: List[bool] 

        """ 

        current_max=max(candies) 

        result=[] 

        for i in range(len(candies)): 

            if candies[i]+extraCandies>=current_max: 

                result.append(True) 

            else: 

                result.append(False) 

        return result 
```

## Proof:
<img width="674" height="484" alt="image" src="https://github.com/user-attachments/assets/7be470a4-d9b3-4a0c-ab74-ccb899b833ac" />


### 1. Problem in my own words.

Given an array 'candies', where each element is the number of candies a particular kid has. And given an 'extracandies' integer, return a list of booleans indicating whether each child given the additional extracandies can have the greatest number of candies among all the kids.

### 2. Key idea/pattern.

I used array traversal. I find and store the maximum number of candies among all the kids before the extracandies are given. Then loop through candies list and check if the current kid after receiving the extracandies can have total candies which exceed or be equal to the maximum number of candies. This works because we only need to compare the total candies of each kid with the maximum number of candies among all the kids.

### 3. Step-by-step approach.

1. Create a 'current_max' variable and store the maximum number of candies in the candies list
2. Create an empty array 'result' to store the boolean values
3. loop through the candies list for the length of the list
4. if candy of the current kid plus the extracandies exceed or equal to the current_max, append True to result
4. if not, append False to result
5. return the result

### 4. Walkthrough.

candies = [2,3,5,1,3], extraCandies = 3

Current_max=5

| i | Candies[i] | candies[i]+extraCandies | result |
|---|---|---|---|
| 0 | 2 | 5 | True |
| 1 | 3 | 6 | True |
| 2 | 5 | 8 | True |
| 3 | 1 | 4 | False |
| 4 | 3 | 6 | True |

### 5. Complexity.

**Time:** O(n) - I iterate through the loop once to compare each element plus the extracandies with the maximum number of candies.

**Space:** O(n): I created a result array with the length equal to the length of the candies list.

### 6. Edge cases.

While comparing the total candies of each kid with the maximum number of candies we should consider multiple kids to have greatest number of candies so we should check if its equal to or greater than the original maximum.

### 7. Attempts and mistakes

My first version produces a wrong answer because I only checked if candies[i] is strictly greater than the original maximum. I didnt consider the fact that multiple kids can have greatest number of candies
