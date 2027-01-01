# 374. Guess Number Higher or Lower — Easy — Binary Search

## Accepted code (language: Python)

```python
# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num):

class Solution(object):
    def guessNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        def gues(l,r):
            mid=(r+l)//2
            x=guess(mid)
            if x==0:
                return mid
            elif x==-1:
                return gues(l,mid-1)
            else:
                return gues(mid+1,r)
            
        return gues(1,n)
```

## Proof:

<img width="658" height="353" alt="image" src="https://github.com/user-attachments/assets/4510659f-11f5-45d4-8a0a-1ad7b0bc2f0e" />

### 1. Problem in my own words.

Given a number n, guess the picked number from 1 to n.

### 2. Key idea/pattern.

I used a recursive function which takes l and r as parameters. I then called the given guess function by passing the middle number and assigned the returned value to x.

If x is equal to 0, I returned mid. If not, I checked if x is equal to -1, if so I called the function by passing l and mid-1 since it means the number I guessed is greater than the picked number. Otherwise I called the function by passing mid+1 and r.

### 3. Step-by-step approach.

1. Create a recursive function gues that takes l and r as parameters.
2. Calculate (r+l)//2 and store it in mid
3. Call the guess function by passing mid and assign the returned value to x.
4. If x is equal to 0 return mid.
5. If x is equal to -1 return gues(l,mid-1). Otherwise return gues(mid+1,r).
6. Outside the function return gues(1,n).

### 4. Walkthrough.

n=10, pick=6

1. l=1, r=10, mid=5, x=1, gues(6,10).
2. l=6, r=10, mid=8, x=-1, gues(6,7).
3. l=6, r=7, mid=6, x=0.

Return 6.

### 5. Complexity.

**Time: O(logn)** - At each function call the number of elements are reduced by half.

**Space: O(logn)** - I created a few variables which take O(1) space. I also used a recursive function which takes O(logn) space at worst.

### 6. Edge cases.

- If n is equal to 1, return 1.

### 7. Attempts and mistakes.

No significant attempts and mistakes.
