11. Container With Most Water  Medium   Two Pointers

Accepted code (language: Python 3)

```python
class Solution(object):

    def maxArea(self, height):

        """
        :type height: List[int]
        :rtype: int
        """

        max_amount=0

        l=0

        r=len(height)-1

        while l<r:

            x=min(height[l],height[r])

            if x*(r-l)>max_amount:

                max_amount=x*(r-l)

            if x==height[l]:

                l+=1

            else:

                r-=1

        return max_amount
```

Proof:

![Uploading image.png…]()


1. Problem in my own words. Given an array of integers representing vertical lines. Considering a container is formed by two vertical lines and the difference between their indices – the width, return the maximum amount of water that can be stored by a container.

2. Key idea/pattern.  I used two pointers. One starting from the left and one from the right. Then I iterated through the array and calculated the area of a container by multiplying the minimum of the two vertical lines by the difference between their indices. Then to know which pointer to move, I compared the heights of the two vertical lines and moved the pointer at the shorter line.

3. Step-by-step approach.

1. Initialize a max_amount variable to 0

2. Initialize a left and right pointers to 0 and last index of the array respectively

3. Iterate through the array and calculate  min(height[l],height[r]) and store it in x.

4. Multiply x by the difference between the two pointers to calculate the area. If the area exceeds the current max_amount, update max_amount to that value.

5. If the minimum value(x) is the left height increment l, Otherwise, decrement r

6. return max_amount

4. Walkthrough.

height = [1,8,6,2,5,4,8,3,7]

| l | r | x | Max_amount | area |
|---|---|---|---|---|
| 0 | 8 | 1 | 8 | 8 |
| 1 | 8 | 7 | 49 | 49 |
| 1 | 7 | 3 | 49 | 18 |
| 1 | 6 | 8 | 49 | 40 |
| 1 | 5 | 4 | 49 | 16 |
| 1 | 4 | 5 | 49 | 15 |
| 1 | 3 | 2 | 49 | 4 |
| 1 | 2 | 6 | 49 | 6 |

Return max_amount

5. Complexity.

Time: O(n) - I iterated through the array once. The if conditions and the comparisions take only a constant time.

Space: O(1) - I used only few variables – r, l, x and max_amount.

6. Edge cases.

If the two vertical lines have equal heights, we can move either of the two pointers. so the solution will still work fine.

7. Attempts and mistakes

On my first attempt, I tried to use two pointers both start from the left. And I continously checked for the maximum area. This attempt failed because I couldn't cover the possible optimal solutions.
