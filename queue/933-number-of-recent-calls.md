# 933. Number of Recent Calls  Easy   Queue

Accepted code (language: Python 3)

```python
from collections import deque

class RecentCounter(object):

    def __init__(self):

        self.req=deque()

    def ping(self, t):

        """
        :type t: int
        :rtype: int
        """

        self.req.append(t)

        while self.req[0]<t-3000:

            self.req.popleft()

        return len(self.req)
```

Proof:
<img width="663" height="377" alt="image" src="https://github.com/user-attachments/assets/a0c3d6d5-96ef-4b3a-9c7d-9dc56eafd6bd" />


## 1. Problem in my own words.

Given a RecentCounter class, implement it by first initializing it with 0 recent requests then when a request is made by the ping method, return the number of requests with in the last 3000milliseconds timeline

## 2. Key idea/pattern.

I created an empty queue and initialized it. In the ping function, I appended the current time to queue. And while the first element of the queue is lessthan the difference between the current time and 3000ms, I kept popping the left element from the queue. Then I returned the length of the queue. This works because i am constantly popping the times that are 3000ms greater than the current time.

## 3. Step-by-step approach.

1. Create an empty queue self.req in the init function.

2. In the ping function, append the current time t to self.req.

3. While the first element of the queue is less than t-3000, pop the left element from self.req.

4. Return the length of self.req.

## 4. Walkthrough.

Input

["RecentCounter", "ping", "ping", "ping", "ping"]

[[], [1], [100], [3001], [3002]]

Self.req=[]

| function | t | t-3000 | Self.req | return |
| - | - | - | - | - |
| RecentCounter | - | - | [] | null |
| ping | 1 | -2999 | [1] | 1 |
| ping | 100 | -2900 | [1,100] | 2 |
| ping | 3001 | 1 | [1,100,3001] | 3 |
| ping | 3002 | 2 | [100,3000,3002] | 3 |

## 5. Complexity.

Time: O(n) - Appending takes O(1), and continuously popping the left element takes at worst O(n).

Space: O(n) - I created a queue self.req to store the requests

## 6. Edge cases.

If a request was made exactly 3000ms before the current time, it remains in the queue since I only pop elements less than t-3000.

If all previous requests are outside the last 3000ms, I keep popping the left element until only the current request remains.

## 7. Attempts and mistakes.

On my first attempt, I counted each request in self.req if it was greater than or equal to t-3000. I checked each request individually , which was slow, so I used a queue.
