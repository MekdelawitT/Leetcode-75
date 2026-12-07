# 643. Maximum Average Subarray I Easy   Sliding Window 

Accepted code (language: Python 3) 

```python
class Solution(object): 

    def findMaxAverage(self, nums, k): 

        """ 

        :type nums: List[int] 

        :type k: int 

        :rtype: float 

        """ 

         

        s=sum(nums[:k]) 

        max_value=s 

 

        for i in range(k,len(nums)): 

            s+=(nums[i]-nums[i-k]) 

            if s>max_value: 

                max_value=s 

        

        return max_value/float(k) 

``` 

         

 

         

## Proof: 


 <img width="646" height="457" alt="image" src="https://github.com/user-attachments/assets/bef116d6-d8f5-44d6-a62c-64598b021d81" />


### 1. Problem in my own words.

Given an array of integers and an integer k, return the maximum average that can be found from any consecutive subarray of length k.   

### 2. Key idea/pattern.

I used a fixed-size sliding window. First, calculate the sum of the first k consecutive elements and iterate through the array starting from k, adding to and subtracting from the sliding window and updating the maximum sum. At the end, divide the maximum sum by k to find the maximum average. 

### 3. Step-by-step approach.

1. calculate the sum of the first k elements of the array and store it in s. 

2. Set the max_value variable to s 

3. Iterate through the array starting from k and add the next element to the sliding window while subtracting the first element leaving the window. 

 

4. If s is greater than max_value update max_value to that value 

5. After the loop return max_value divided by float k. 

### 4. Walkthrough.

nums = [1,12,-5,-6,50,3], k = 4 

S=2 

Max_value=2 

| i | Nums[i-k] | nums[i] | s | Max_value |
|---|---|---|---|---|
| 4 | 1 | 50 | 51 | 51 |
| 5 | 12 | 3 | 42 | 51 |

Return max_value/float(k) 

 

### 5. Complexity.

Time: O(n) - I iterated through the loop once. Finding the sum initially and continuously adding and subtracting numbers takes a constant time. 

Space: O(1) - I only used a few variable – s,i,max_value 

### 6. Edge cases.

The problem asks for a float return value, so u should convert either max_value or the integer k to a float before dividing. 

### 7. Attempts and mistakes

On my first attempt, I just returned the maximum sum divided by the integer k, which led to an integer answer instead of a float. 

 

 

 

 

 

 

 

 

 

 

 

 

 

 
