334. Increasing Triplet Subsequence  Medium   Array / String  

Accepted code (language: Python 3) 

```python
class Solution(object): 

    def increasingTriplet(self, nums): 

        """ 

        :type nums: List[int] 

        :rtype: bool 

        """ 

         

        i=float("inf") 

        j=float("inf") 

        for k in nums: 

            if k<i and k<j: 

                i=k 

            elif k>i and k<j: 

                j=k 

            elif k>i and k>j: 

                return True 

        return False 
```

Proof:  
<img width="684" height="445" alt="image" src="https://github.com/user-attachments/assets/65bab817-e387-456f-907a-15a045f07640" />


1. Problem in my own words. Given an array, return True if there are three indices such that each index and the number it represents are greater than the previous ones, otherwise False. 

2. Key idea/pattern.  I used a for loop to iterate through the array. I used two variables, one for the possible first value and the other for the possible second value. I kept updating them whenever i found a smaller value and compared them with the third value to check if an increasing triplet exists. This works because if i find a third number that is greater than the second number, it means increasing indices exist even though i couldn't explicitly store the indices.  

3. Step-by-step approach. 

1. Create two variables i and j and initialize them to the infinity. They represent teh possible first and second numbers. 
2. Iterate through the array 
3. If I find a value which is less than both the first and the second number, update the first number to that value. 
4. Or if I find a value greater than the first number but smaller than the second number,  update the second number to the value. 
5. Or if I find a value which is greater than both the first and second number, return true. 
6.  After the loop, return False 

4. Walkthrough. 

nums = [1,2,3,4,5] 

i=infinity 

J=infinity 

| i | j | k | I after the iteration | J after the iteration |
|---|---|---|---|---|
| infinity | infinity | 1 | 1 | infinity |
| 1 | infinity | 2 | 1 | 2 |
| 1 | 2 | 3 | 1 | 2 |

Return True 

5. Complexity. 

Time: O(n) - The for loop traverses once through the array of n length. The if conditions take a constant time.  

Space: O(1) - I only created two integer variables. No additional data structure is used. 

6. Edge cases. Duplicate elements cannot form an increasing sequence, so all comparisons shall be strictly greater than or strictly less than. 

7. Attempts and mistakes 

On my first version, I initialized three variables i, j and k to store the possible first number, second number and third number respectively. I also initialized ni to store the next possible index for i.  I iterated through the array, using i as the first candidate and j as the second candidate. I kept updating j whenever I found a smaller value than the current nums[j]. I also used k to search for a possible third value. Meanwhile, I updated ni only once to preserve the next possible smaller first candidate. If I reached the end of the array without finding a triplet, I restarted the search using ni as the new i, i+1 as the new j and J+1 as the new k. This approach failed and, it was complicated as it involves various nested conditions. 

Then I watched a youtube video explaining the greedy approach. It helped me understand that i could only use two variables to represent the possible first and second numbers.
