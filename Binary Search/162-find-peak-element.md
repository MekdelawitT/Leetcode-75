# 162. Find Peak Element — Medium — Binary Search

## Accepted code (language: Python)

```python
class Solution(object):
    def findPeakElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l=0
        r=len(nums)-1
        while l<r:
            mid=(r+l)//2
            if nums[mid]>nums[mid+1]:
                r=mid
            else:
                l=mid+1
        return l
```

## Proof:

<img width="665" height="380" alt="image" src="https://github.com/user-attachments/assets/fb5e6d68-d329-40d9-a26b-2892975ef3f3" />


### 1. Problem in my own words.

Given a list, return the index of an element which is greater than both the previous and the next element.

### 2. Key idea/pattern.

I used two pointers. One starting from the left and one from the right. Then inorder to know which pointer to move, I compared the middle element with the element next to it.

If the middle element is smaller, I moved the left pointer to the next element. Otherwise, I moved the right pointer to the middle element.

### 3. Step-by-step approach.

1. Set the left and right pointers to 0 and the last index of the array respectively.
2. While l is less than r, calculate (r+l)//2 and store it in mid.
3. Check if nums[mid] is greater than nums[mid+1]. If so, update r to mid.
4. If not, update l to mid+1.
5. After the loop return l.

### 4. Walkthrough.

nums = [1,2,3,1]

l=0, r=3

1. mid=1, 2 < 3, so l=2.
2. mid=2, 3 > 1, so r=2.

Return l=2.

### 5. Complexity.

**Time: O(logn)** - At each iteration the number of elements to be checked is reduced by half.

**Space: O(1)** - I only created few variables l, r and mid.

### 6. Edge cases.

- If there is only one element in the array, both l and r will be 0, so return 0.

### 7. Attempts and mistakes.

On my first attempt, I thought of comparing the middle element with both the previous and the next element.
