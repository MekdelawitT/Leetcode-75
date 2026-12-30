# 2336. Smallest Number in Infinite Set — Medium — Heap/Priority Queue

## Accepted code (language: Python)

```python
import heapq

class SmallestInfiniteSet(object):

    def __init__(self):
        self.current=1
        self.s=set()
        self.q=[]

    def popSmallest(self):
        """
        :rtype: int
        """
        if self.q:
            ans=heapq.heappop(self.q)
            self.s.add(ans)
            return ans

        ans=self.current
        self.s.add(ans)
        self.current+=1
        return ans

    def addBack(self, num):
        """
        :type num: int
        :rtype: None
        """
        if num in self.s:
            self.s.remove(num)
            heapq.heappush(self.q,num)
```

## Proof:

![Uploading image.png…]()

### 1. Problem in my own words.

Given an infinite set of positive integers, create two functions. One to remove and return the smallest element in the set and the other to add a given element if it doesn't exist in the set.

### 2. Key idea/pattern.

Since I am given an infinite set of consecutive positive integers, I can simply create a small queue to store the elements I deleted and later added back. I used a min heap so that I can always get the smallest of those elements.

I started from 1 and incremented it by 1 each time I am asked to pop the smallest element. I also created a set to store the elements I removed and a heap where I placed the elements I added back.

In the popSmallest function, if there is an element in the heap I popped it, added it to the set and returned it. Otherwise, I added the value of self.current to the set and returned its value after storing it in ans and incrementing self.current by 1.

In the addBack function, if the element exists in the set I removed it from the set and pushed it onto the heap.

### 3. Step-by-step approach.

1. Create a self.current variable and initialize it to 1.
2. Create an empty set self.s and an empty list self.q.
3. In the popSmallest function, if there is an element in self.q, pop the root of the heap and assign it to ans.
4. Add ans to the set and return ans.
5. Otherwise, assign self.current to ans and add it to the set.
6. Increment self.current by 1 and return ans.
7. In the addBack function, if num exists in the set, remove it from the set and push it onto the heap.

### 4. Walkthrough.

self.current=1, self.s=set(), self.q=[]

1. popSmallest(), self.s={1}, return 1.
2. popSmallest(), self.s={1,2}, return 2.
3. addBack(1), self.s={2}, self.q=[1].
4. popSmallest(), self.s={1,2}, self.q=[], return 1.

### 5. Complexity.

**Time: O(logn)** - Pushing and popping an element from the heap takes O(logn) time at worst.

**Space: O(n)** - I created a set and a list for the elements I removed and added back respectively.

### 6. Edge cases.

- If add back is called twice for the same element, it wouldn't exist in the set the second time since I already removed it the first time.

### 7. Attempts and mistakes.

On my first attempt, I thought of placing all the elements in a queue since they are already in order. But then I realized I can't do that since there are an infinite number of elements.
