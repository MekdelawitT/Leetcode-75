# **1732. Find the Highest Altitude  Easy   Prefix Sum**

**Accepted code (language: Python 3)**

```python
class Solution(object):

    def largestAltitude(self, gain):

        """

        :type gain: List[int]

        :rtype: int

        """

        maxx=0

        j=0

        for i in range(len(gain)):

            j+=gain[i]

            if j>maxx:

                maxx=j

        return maxx
```

**Proof:**
<img width="666" height="418" alt="image" src="https://github.com/user-attachments/assets/2ef6b20d-577d-4cf1-828f-5f0cf008f7b0" />


## 1. Problem in my own words.

Given an array that represents the net gain in altitude between two consecutive elements, return the highest altitude. Assume the start is 0.

## 2. Key idea/pattern.

I used a prefix sum algorithm. I iterated through the array and kept adding the elements while also comparing the current sum with the current maximum.

## 3. Step-by-step approach.

1. Create j and maxx variables and set them to 0.

2. Iterate through the array.

3. Add the elements to j.

4. Check if j exceeds maxx. If so, update maxx to that value

5. return maxx.

## 4. Walkthrough.

```python
gain = [-5,1,5,0,-7]

Maxx=0

J=0
```

| i | Gain[i] | j | maxx |
|---|---|---|---|
| 0 | -5 | -5 | 0 |
| 1 | 1 | -4 | 0 |
| 2 | 5 | 1 | 1 |
| 3 | 0 | 1 | 1 |
| 4 | -7 | -6 | 1 |

Return maxx

## 5. Complexity.

**Time:** O(n) - I iterated through the array once.

**Space:** O(1) -  I only used a few variables: j and maxx.

## 6. Edge cases.

The maxx variable should be set to 0, because even if all the elements are negative, since the biker started at 0, the maximum altitude will be 0.

## 7. Attempts and mistakes

My first version used a new array to store the new altitudes then returned the maximum value in the array. It worked but took O(n) space.
