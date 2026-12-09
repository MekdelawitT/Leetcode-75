# **724. Find Pivot Index  Easy   Prefix Sum**

**Accepted code (language: Python 3)**

```python id="2x7q9m"
class Solution(object): 

    def pivotIndex(self, nums): 

        """ 

        :type nums: List[int] 

        :rtype: int 

        """ 

        rsum=sum(nums) 

        lsum=0 

        for i in range(len(nums)): 

            rsum-=nums[i] 

            if lsum==rsum: 

                return i 

            lsum+=nums[i] 

        return -1 
```

**Proof:**
<img width="677" height="425" alt="image" src="https://github.com/user-attachments/assets/2baca21f-c8d4-4b2b-8386-2e0f7bec2132" />


## 1. Problem in my own words.

Given an array, return an index where the sum all elements to the right of the index is equal to the sum of all elements to the left

## 2. Key idea/pattern.

I used a prefix sum algorithm. I stored the sum of all elements in the array in rsum variable and created lsum variable to represent the left sum. Then, I iterated through the array and subtracted the current element from rsum. Then, I checked if lsum was equal to rsum. If they were equal, return the current index. Otherwise, I added the current element to lsum.

## 3. Step-by-step approach.

1. Calculate the sum of the elements in the array and store it in rsum variable.

2. Create lsum variable and set it to 0.

3. iterate through the array

4. Subtract the current element from rsum

5. Check whether lsum is equal to rsum. If so, return the current index.

6. After the loop return  -1.

## 4. Walkthrough.

```python id="8cx7vm"
nums = [1,7,3,6,5,6]

Rsum= 28
```

| i | nums[i] | rsum | lsum |
|---|---|---|---|
| 0 | 1 | 27 | 0 |
| 1 | 7 | 20 | 1 |
| 2 | 3 | 17 | 8 |
| 3 | 6 | 11 | 11 |

Return i

## 5. Complexity.

Time: O(n) - I iterated through the array once. The if condition and the initial summation takes constant time.

Space: O(1) -  I only used a few variables: rsum and lsum.

## 6. Edge cases.

Since there are no elements to the left of the first element, the lsum shall be initialized to 0. 

The current element should be subtracted from rsum before comparing the two variables. this allows the final element to have rsum of 0.

## 7. Attempts and mistakes

My first version was successful. So i had no attempts and mistakes.
