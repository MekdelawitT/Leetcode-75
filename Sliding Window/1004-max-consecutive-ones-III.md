# **1004. Max Consecutive Ones III   Medium   Sliding Window**

Accepted code (language: Python 3)

class Solution(object):

    def longestOnes(self, nums, k):

        """

        :type nums: List[int]

        :type k: int

        :rtype: int

        """

        l=0

        r=0

        max_c=0

        while r<len(nums):

            if k>0:

                if nums[r]==0:

                    k-=1

                r+=1

            elif k==0 and nums[r]==1:

                r+=1

            else:

                if r-l>max_c:

                    max_c=r-l

                if nums[l]==0:

                    k+=1

                l+=1

        if r-l>max_c:

            max_c=r-l

        return max_c


# Proof:

<img width="662" height="487" alt="image" src="https://github.com/user-attachments/assets/bfc63205-056f-490c-9e76-559a00bf4b7e" />


## 1. Problem in my own words.

Given an array of 0's and 1's and an integer k, return the maximum number of consecutive ones, tolerating at most k zeroes.

## 2. Key idea/pattern.

I used a variable-size sliding window. I started from the left side, and used two pointers, l and r, for the left side and right side of the window. Then, I kept incrementing r, if the next element is 1 or if its a 0 but k is greater than 0.  Then if k is 0 and the next element is also 0, I decrease the window size by incrementing l until find a zero element on the left side. After finding a zero element I incremented k, and continue the process.

## 3. Step-by-step approach.

1. Create l, r and max_c variables and set them all to 0

2. Iterate through the array until the r variable equals the length of the array.

3. If k>0, check if the current element is also 0. if so, decrement k by 1.

4. Increment r by 1

5. Otherwise, if k is equal to 0 and the current element is 1, increment r by 1

6. Otherwise, check if the length of the window(r-l) exceeds max_c, if so, update max_c to that value

7. Check if the first element of the window is 0. If so, increment k by 1

8. Increment l by 1

9. After the loop, check if the current window size exceeds the max_c. If so update max_c to the value.

10. Return max_c

## 4. Walkthrough.

nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2

L=0

R=0

Max_c=0

| l | r | Nums[l] | Nums[r] | k | Max_c |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 2 | 0 |
| 0 | 1 | 1 | 1 | 2 | 0 |
| 0 | 2 | 1 | 1 | 2 | 0 |
| 0 | 3 | 1 | 0 | 1 | 0 |
| 0 | 4 | 1 | 0 | 0 | 0 |
| 0 | 5 | 1 | 0 | 0 | 5 |
| 1 | 5 | 1 | 0 | 0 | 5 |
| 2 | 5 | 1 | 0 | 0 | 5 |
| 3 | 5 | 0 | 0 | 1 | 5 |
| 4 | 5 | 0 | 0 | 0 | 5 |
| 4 | 6 | 0 | 1 | 0 | 5 |
| 4 | 7 | 0 | 1 | 0 | 5 |
| 4 | 8 | 0 | 1 | 0 | 5 |
| 4 | 9 | 0 | 1 | 0 | 5 |
| 4 | 10 | 0 | 0 | 0 | 5 |
| 5 | 10 | 0 | 0 | 1 | 5 |

R=11

Max_c=11-5=6

Return max_c

## 5. Complexity.

Time: O(n) - I iterated through the array using the r and l pointers. The total number of movements is at most 2n, so the time complexity becomes O(n).

Space: O(1) -  I only used a few variables: r, l and max_c.

## 6. Edge cases.

The loop stops when r reaches the length of the array.

The window size must also be checked after the loop because the last window might be the maximum.

## 7. Attempts and mistakes.

On my first attempt, I used a separate loop to make the initial window by including elements until k became 0 and the right side of the window reached another 0. Then, I used another loop to continue expanding the window. I also used a while loop to move the left pointer until I found a zero to remove. This made the implementation much more complicated.
