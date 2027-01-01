# 875. Koko Eating Bananas — Medium — Binary Search

## Accepted code (language: Python)

```python
class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        l=1
        r=max(piles)

        while l<r:
            mid=(r+l)//2
            summ=0

            for i in range(len(piles)):
                summ+=(piles[i]+mid-1)//mid

            if summ<=h:
                r=mid
            else:
                l=mid+1

        return l
```

## Proof:

![Uploading image.png…]()

### 1. Problem in my own words.

Given a list of integers that represents the number bananas, return the minimum number of bananas that can be eaten per hour to finish all the bananas within h hours.

### 2. Key idea/pattern.

I used two pointers. One starting from 1 and the other from the maximum element in piles. I iterated through piles and added the result of dividing each element by mid. If summ exceeds h, I moved the left pointer to mid+1. Otherwise, I moved the right pointer to mid.

### 3. Step-by-step approach.

1. Set the left and right pointers to 1 and max(piles) respectively.
2. While l is less than r, calculate (r+l)//2 and store it in mid.
3. Create a variable summ and initialize it to 0.
4. Loop through piles and at each iteration add (piles[i]+mid-1)//mid to summ.
5. After the loop, if summ exceeds h update l to mid+1. Otherwise update r to mid.
6. After the while loop return l.

### 4. Walkthrough.

piles = [3,6,7,11], h = 8

l=1, r=11

1. mid=6, summ=6, r=6.
2. mid=3, summ=10, l=4.
3. mid=5, summ=8, r=5.
4. mid=4, summ=8, r=4.

Return l=4.

### 5. Complexity.

**Time: O(nlogm)** - Where n and m are the length of piles and the maximum element in piles respectively. At each iteration the number of values is reduced by half. I also iterated through the whole list at each iteration.

**Space: O(1)** - I only created few variables l, r, mid and summ.

### 6. Edge cases.

- If the number of hours is equal to the number of piles, each pile has to be finished within an hour so return max(piles).

### 7. Attempts and mistakes.

On my first attempt, I returned mid if summ is equal to h. But then I realized that it is possible to finish all the bananas within the same number of hours. So I assigned mid to r instead.
