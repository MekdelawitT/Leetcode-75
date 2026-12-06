# 283. Move Zeroes   Easy   Two Pointers  

## Accepted code (language: Python 3)

```python
class Solution(object): 

    def moveZeroes(self, nums): 

        """ 

        :type nums: List[int] 

        :rtype: None Do not return anything, modify nums in-place instead. 

        """ 

 

        p1=0 

        p2=1 

        while p2<len(nums): 

            if nums[p1]==0: 

                if nums[p2]!=0: 

                    nums[p1],nums[p2]=nums[p2],nums[p1] 

                    p1+=1 

                    p2+=1 

                else: 

                    p2+=1 

            else: 

                p1+=1 

                p2+=1 
 

```

## Proof:

<img width="681" height="498" alt="image" src="https://github.com/user-attachments/assets/8360673c-25e8-4581-94a2-3ca609e69aac" />


### 1. Problem in my own words.

Given array, modify it in such a way that, move all the zeroes to the end of the array without disturbing the original order of the non-zero elements  

### 2. Key idea/pattern.

 I used two pointers and iterated through the array, where the first pointer searches for a zero number and the second pointer searches for the next non-zero number. Then, I will interchange their values.   

### 3. Step-by-step approach.

1. Initialize the first pointer to 0  and the second pointer to 1. 
2. Iterate through the array and check if the value of p1 is 0. 
3. If so, check for the value at p2. If the value at p2 is not 0, interchange the values at p1 and p2 and increment both variables by one. Otherwise, increment p2 by 1.  
4. If the value of p1 is not 0, increment both variables by 1 

### 4. Walkthrough.

nums = [0,1,0,3,12] 

P1=0 

P2=1 

| p1 | Nums[p1] | Nums[p2] | p2 | nums |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | [1,0,0,3,12] |
| 1 | 0 | 0 | 2 | [1,0,0,3,12] |
| 1 | 0 | 3 | 3 | [1,3,0,0,12] |
| 2 | 0 | 12 | 4 | [1,3,12,0,0] |

### 5. Complexity.

Time: O(n) - I iterated through the array once. The if conditions take only a constant space. 

Space: O(1) - I modified the array in place. I used only a few variables – p1 and p2. 

### 6. Edge cases.

If p2 reaches the last index, it means there are no more elements to check. So, the loop should check that condition. 

### 7. Attempts and mistakes

On my first attempt, I used separate if conditions for each cases instead of using branched conditions. This made the solution slower.
