# 215. Kth Largest Element in an Array — Medium — Heap/Priority Queue

## Accepted code (language: Python)

```python
import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        q=[]

        for i in range(len(nums)):
            heapq.heappush(q,-nums[i])

        for i in range(k):
            ans=heapq.heappop(q)

        return -ans
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given a list of integers and a value k, return the kth largest element.

### 2. Key idea/pattern.

I created an empty list q and iterated through nums and at each iteration I pushed the negative of the current element onto the heap. The reason i used the negative of each element is because heapq forms a min heap and I need a max heap.

I then iterated through a loop k times and at each iteration I popped the root of the heap and assigned its value to ans. After the loop I returned the negative of ans.

### 3. Step-by-step approach.

1. Create an empty list q.
2. Iterate through a loop for the length of nums.
3. At each iteration append -nums[i] onto the heap.
4. Iterate through a loop k times.
5. At each iteration pop the root of the heap and assign its value to ans.
6. After the loop return -ans.

### 4. Walkthrough.

nums = [3,2,1,5,6,4], k = 2

After the first loop,

q=[-6,-5,-4,-2,-3,-1]

1. i=0, ans=-6, q=[-5,-3,-4,-2,-1]
2. i=1, ans=-5, q=[-4,-3,-1,-2]

Return -ans

### 5. Complexity.

**Time: O(nlogn)** - I iterated through nums once and pushing each element onto the heap takes O(logn) time at worst. I also popped k elements from the heap which takes O(klogn) time.

**Space: O(n)** - I created a list q which contains all elements of nums.

### 6. Edge cases.

- If there are repeated elements, I already considered this since I pushed each element onto the heap regardless of whether it already exists or not.

### 7. Attempts and mistakes.

No significant attempts and mistakes.
