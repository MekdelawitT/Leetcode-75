# 735. Asteroid Collision  Medium  Stack

**Accepted code (language: Python 3)**

```python
class Solution(object):

    def asteroidCollision(self, asteroids):

        """
        :type asteroids: List[int]
        :rtype: List[int]
        """

        ans=[]
        i=0

        while i<len(asteroids):

            if ans and asteroids[i]<0:

                if ans[-1]<0:

                    ans.append(asteroids[i])

                elif ans[-1]==-asteroids[i]:

                    ans.pop()

                elif min(ans[-1],-asteroids[i])==ans[-1]:

                    ans.pop()
                    i-=1

            else:

                ans.append(asteroids[i])

            i+=1

        return ans


```

# Proof
![Uploading image.png…]()


## 1. Problem in my own words.

Given an array of asteroids, return the remaining asteroids after collisions between two asteroids moving towards each other. If both have the same size, both will disappear; otherwise, the smaller one will disappear.

## 2. Key idea/pattern.

I created an empty list to store the remaining asteroids. Then I iterated through the asteroids and checked if the current element has a negative direction. If so, I checked if the last element in ans also has a similar direction. If so, I appended the element. Otherwise, I checked if the last element has the same size but a different direction. If so, I popped the last element. Otherwise, I compared their sizes. If the current asteroid is larger, I popped the last element.

## 3. Step-by-step approach.

1. Create an empty list ans.

2. Iterate through the array.

3. If ans has elements in it and if the current element is negative:

   - Check if the last element of ans is negative. If so, append the current element to ans.
   - Otherwise, check if the last element of ans is equal to the negative of the current element. If so, pop the last element.
   - Otherwise, check if the minimum of the last element of ans and the negative of the current element is equal to the last element. If so, pop the last element and decrement i by 1.

4. Otherwise, append the current element to ans.

5. Increment i by 1.

6. Return ans.

## 4. Walkthrough.

**asteroids = [5,10,-5]**

Ans=[]

| i | Asteroid[i] | Ans[-1] | ans |
|---|---|---|---|
| 0 | 5 | - | [5] |
| 1 | 10 | 5 | [5,10] |
| 2 | -5 | 10 | [5,10] |

Return ans

## 5. Complexity.

**Time:** O(n) - I iterated through the array once which takes O(n). I may go back through the stack to check for further collisions which takes O(n) at the worst.

**Space:** O(n) - I created a list ans

## 6. Edge cases.

When the first element is a negative number, ans is empty, so the condition fails and the asteroid is appended directly.

When all asteroids move in the same direction, no collisions occur, so all asteroids are appended to ans.

When one asteroid destroys multiple consecutive asteroids, I decrement i to check for further collisions until the current asteroid survives or is destroyed.

## 7. Attempts and mistakes

On my first attempt, I used a loop to keep checking for collisions and popped the last asteroid when it was smaller than the current asteroid. However, I didn't consider the fact that consecutive collisions may occur.

Also, I didn't consider the fact that asteroids moving in opposite directions can appear at the beginning. So I shall check if ans exists at first.
