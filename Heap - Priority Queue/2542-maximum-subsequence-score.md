# 2542. Maximum Subsequence Score — Medium — Heap/Priority Queue

## Accepted code (language: Python)

```python
import heapq

class Solution(object):
    def maxScore(self, nums1, nums2, k):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type k: int
        :rtype: int
        """
        arr=[]
        q=[]
        summ=0
        maxx=0

        for i in range(len(nums1)):
            arr.append([nums2[i],nums1[i]])

        arr.sort(reverse=True)

        for i in range(len(arr)):
            heapq.heappush(q,arr[i][1])
            summ+=arr[i][1]

            if len(q)>k:
                summ-=heapq.heappop(q)

            if len(q)==k:
                maxx=max(maxx,summ*arr[i][0])

        return maxx
```

## Proof:

<img width="665" height="368" alt="image" src="https://github.com/user-attachments/assets/a0062751-8fca-4210-89f3-2a35f1c16023" />


### 1. Problem in my own words.

Given two lists of integers and a value k, choose k indices and return the maximum product of the sum of the elements at the indices in nums1 and the minimum of the elements at the indices in nums2.

### 2. Key idea/pattern.

Since the indices chosen for nums1 should also work for nums2, I created another list arr to store the elements of both lists at the same index together as a list. I placed the element from nums2 first since I need to sort the lists based on the values of nums2.

I then sorted arr in decreasing order and iterated through it. At each iteration I pushed the second element onto a heap and added its value to summ. Once the length of the heap exceeds k, I removed the smallest element.

If the length of the heap is equal to k, I multiplied summ by the first element of the current list and if the product exceeds the previous maximum, I updated the maximum to the value.

### 3. Step-by-step approach.

1. Create two empty lists arr and q.
2. Create two variables summ and maxx and initialize them to 0.
3. Loop through both lists for the length of nums1.
4. At each iteration append the element from nums2 and nums1 onto arr.
5. Sort arr in decreasing order.
6. Loop through arr for its length.
7. At each iteration push arr[i][1] onto the heap and increment summ by its value.
8. Check if the length of the heap exceeds k, if so pop the root of the heap and decrement summ by the value popped.
9. If the length of the heap is equal to k, update maxx to the maximum of maxx and summ*arr[i][0].
10. Return maxx.

### 4. Walkthrough.

nums1 = [1,3,3,2], nums2 = [2,1,3,4], k = 3

arr=[[4,2],[3,3],[2,1],[1,3]]

1. i=0, q=[2], summ=2
2. i=1, q=[2,3], summ=5
3. i=2, q=[1,3,2], summ=6, maxx=12
4. i=3, q=[2,3,3], summ=8, 8×1 is less than 12 so maxx remains 12.

### 5. Complexity.

**Time: O(nlogn)** - Creating arr takes O(n) time and sorting it takes O(nlogn) time. Pushing and popping an element from the heap takes O(logk) time at worst.

**Space: O(n)** - I created a list arr to store the elements of both lists together.

### 6. Edge cases.

- If k is equal to 1, return the maximum of the products of the elements at the same indices in both lists.

### 7. Attempts and mistakes.

On my first attempt, I thought of taking the k largest elements from nums1 so that their sum would be maximum. Then, I looked at the hint and figured out that I could merge the two arrays into one array and sort it based on the values of nums2.
