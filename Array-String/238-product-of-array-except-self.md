238. Product of Array Except Self  Medium   Array / String  

Accepted code (language: Python 3) 

```python
class Solution(object): 

    def productExceptSelf(self, nums): 

        """ 

        :type nums: List[int] 

        :rtype: List[int] 

        """ 

        answer=[1] 

     

        for i in range(1,len(nums)): 

            answer.append(answer[i-1]*nums[len(nums)-i]) 

            

        answer.reverse() 

        prefix=1 

        for i in range(1,len(nums)): 

            answer[i]*=prefix*nums[i-1] 

            prefix*=nums[i-1] 

        return answer 
```
                 

      

Proof:  

![Uploading image.png…]()
 

1. Problem in my own words. Given an array, return an array where each element is the product of all elements of the original array except the particular element. The solution must have a O(n) time complexity and shouldnot use the division operator. 

2. Key idea/pattern.  I implemented a prefix and suffix product algorithm.  I created an array where each element stores the product of all elements to the right of the corresponding element. Then I reversed the array to indicate the suffix products.  Next, I iterated again through the array and multiply each element of the suffix array by the prefix product of all elements to its left. 

3. Step-by-step approach. 

1. Create an array answer with one element 1. 

2. iterate through the given array starting from the second index 

3. Append answer[i-1] * nums[len(nums)-i] to answer 

 

4. Reverse answer to align the suffix products with their original indices. 

5. Initialize a prefix integer to 1 

6. Iterate through the original array and update each element in answer by multiplying its current value by the prefix product and the previous element in nums 

7. Update prefix by multiplying it by the previous element in nums 

8. return answer 

 

4. Walkthrough. 

nums = [1,2,3,4] 

Answer=[1] 

| i | Answer[i-1] | nums[len(nums)-i] | answer |
|---|---|---|---|
| 1 | 1 | 4 | [1,4] |
| 2 | 4 | 3 | [1,4,12] |
| 3 | 12 | 2 | [1,4,12,24] |
 

Answer = [24,12,4,1] 

Prefix=1 

 
| i | Ans[i] before the iteration | Ans[i] after the iteration | prefix |
|---|---|---|---|
| 1 | 12 | 12 | 1 |
| 2 | 4 | 8 | 2 |
| 3 | 1 | 6 | 6 |

 

5. Complexity. 

Time: O(n) - there are  two for loops and each iterates through the array once which makes a O(2n) time complexity and overall, it becomes O(n). 

Space: O(1) - The answer array requires O(n) space, but it is the output array. Other than that, I used an integer prefix which takes a constant space. 

6. Edge cases. 

The first element doesnot have a prefix product and the last element doesnot have a suffix product. Due to that, while iterating through the array i started from the second index. 

7. Attempts and mistakes 

On my first version, I used separate arrays for the suffix product and the prefix product then iterate through them and multiply each product but that takes more space. 

 

 

 

 

