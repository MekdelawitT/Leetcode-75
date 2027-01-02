# 1137. N-th Tribonacci Number — Easy — DP - 1D

## Accepted code (language: Python)

```python
class Solution(object):
    def tribonacci(self, n):
        """
        :type n: int
        :rtype: int
        """
        dic={0:0, 1:1, 2:1}
        def dp(n):
            if n in dic:
                return dic[n]
            else:
                x=dp(n-1)+dp(n-2)+dp(n-3)
                dic[n]=x
                return x
        
        return dp(n)
```

## Proof:

<img width="669" height="372" alt="image" src="https://github.com/user-attachments/assets/24636e15-a1ac-4158-8a51-a3c6111382a1" />


### 1. Problem in my own words.

Given an integer n, return the nth Tribonacci number.

### 2. Key idea/pattern.

I created a dictionary and initialize it with the first three indices as keys and their Tribonacci values as values. Then I used a recursive function and checked if n already exists in the dictionary, if so I returned its value. Otherwise I called the function for n-1, n-2 and n-3 separately and assigned the sum of the returned values to x. I then assigned x to dic[n]. So that I wouldn't have to calculate the same value again.

### 3. Step-by-step approach.

1. Create a dictionary dic and initialize it with {0:0, 1:1, 2:1}.

2. Create a recursive function dp that takes n as a parameter.

3. If n exists in the dictionary, return dic[n].

4. Otherwise assign the sum of dp(n-1), dp(n-2) and dp(n-3) to x.

5. Assign x to dic[n] and return x.

6. Outside the function return dp(n).

### 4. Walkthrough.

`n=5`

`dic={0:0, 1:1, 2:1}`

1. dp(3), x=1+1+0=2, dic[3]=2.

2. dp(4), x=2+1+1=4, dic[4]=4.

3. dp(5), x=4+2+1=7, dic[5]=7.

Return 7.

### 5. Complexity.

**Time: O(n)** - I calculated the value of each number once since I stored the values in a dictionary.

**Space: O(n)** - I created a dictionary which takes O(n) space. I also used a recursive function which takes O(n) space at worst.

### 6. Edge cases.

- If n is equal to 0, 1 or 2, I already considered this by placing their values in the dictionary.

### 7. Attempts and mistakes.

On my first attempt, I didnt use a dictionary instead I called each function separately, but that raised a time limit error.
