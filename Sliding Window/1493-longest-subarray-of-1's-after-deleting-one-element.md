# **1493. Longest Subarray of 1's After Deleting One Element   Medium   Sliding Window**

Accepted code (language: Python 3)

```python
class Solution(object):

    def longestSubarray(self, nums):

        """

        :type nums: List[int]

        :rtype: int

        """

        l=0

        r=0

        d=True

        count=0

        while r<len(nums):

            if nums[r]==0 and d:

                d=False

                r+=1

            elif nums[r]==0 and not d:

                if r-l>count:

                    count=r-l-1

                if nums[l]==0:

                    d=True

                l+=1

            else:

                r+=1

        if r-l>count:

            count=r-l-1

        return count

```

Proof:

<img width="678" height="489" alt="image" src="https://github.com/user-attachments/assets/993b731d-86ea-4c84-9aae-2f4c27ec31f4" />


## 1. Problem in my own words.

Given an array including 0's or 1's, return the maximum number of consecutive 1's, after deleting one element.

## 2. Key idea/pattern.

I used a variable-size sliding window. I started from the left side, and used two pointers, l and r, for the left side and right side of the window. I also used a boolean variable d, to indicate whether I had already deleted one element or not. If there is a 0, the element that has to be deleted must be the zero. I kept incrementing r, if the next element is 1 or if its a 0 but d is True. Then if d is false and the next element is also 0, I decrease the window size by incrementing l until find a zero element on the left side. After finding a zero element I updated d to True, and continue the process.	  

## 3. Step-by-step approach.

1. Create l, r and count variables and set them all to 0. Create a d variable and set to True

2. Iterate through the array until the r variable equals the length of the array.

3. If the current element is 0 and d is true, update d to false and increment r by 1.

4. Otherwise, if the current element is 0 and d is false, check whether the current window size minus 1 exceeds count. If so, update count to that value. Also, check if the left most element of the array is 0. If so, change d's value to True.  increment l by 1

5. Otherwise increment r by 1

6.  After the loop, check if the current window size minus 1 exceeds count. If so update count to the value.

7. Return count

## 4. Walkthrough.

```python
nums = [1,1,0,1]

L=0

R=0

count=0
```

| l | r | Nums[l] | Nums[r] | d | count |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | True | 0 |
| 0 | 1 | 1 | 1 | True | 0 |
| 0 | 2 | 1 | 0 | False | 0 |
| 0 | 3 | 1 | 1 | False | 0 |

```python
R=4

Count=r-l-1=3

Return count
```

## 5. Complexity.

Time: O(n) - I iterated through the array using the r and l pointers. The total number of movements is at most 2n, so the time complexity becomes O(n).

Space: O(1) -  I only used a few variables: r, l, d and count.

## 6. Edge cases.

The loop stops when r reaches the length of the array.

The window size must also be checked after the loop because the last window might be the maximum

While calculating the window size,  always subtract 1 because exactly one element must be deleted. Even if the window contains only 1s, one element stilll has to be deleted.

## 7. Attempts and mistakes

On my first attempt, I didn't subtract one from the sliding window length. I approached the problem as finding the longest window of consecutive 1s rather than considering that exactly one element must be deleted.
