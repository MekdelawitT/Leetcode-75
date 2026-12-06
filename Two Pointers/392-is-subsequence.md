# 392. Is Subsequence   Easy   Two Pointers  

## Accepted code (language: Python 3)

```python
class Solution(object): 

    def isSubsequence(self, s, t): 

        """ 

        :type s: str 

        :type t: str 

        :rtype: bool 

        """ 

        p=0 

         

        for i in t: 

            if p==len(s): 

                return True 

            if i==s[p]: 

                p+=1 

             

        return  p==len(s) 

```

## Proof:

<img width="679" height="439" alt="image" src="https://github.com/user-attachments/assets/33331f43-a580-469e-a5e7-f1be57b15a87" />


### 1. Problem in my own words.

Given two strings return True if the one string is the subsequence of the other.  

### 2. Key idea/pattern.

I used two pointers. One to iterate through one string and the other to iterate through the other string. I keep incrementing the second pointer whenever the current character in one string equals the current character in the other string. I also checked if the second pointer equals the length of the second string to determine whether all its characters were found in the first string. 

### 3. Step-by-step approach.

1. Initialize the p variable to 0 
2. Iterate through the string t.
3. Check if p equals the length of the string s.  
4. If so, return True. Since it means its characters are already find in t 
5. Otherwise, check if the current character in i is equal to the value at p. If so increment p by 1.
6. After the loop return p==len(s)

### 4. Walkthrough.

s = "abc", t = "ahbgdc" 

P=0 

| i | p | S[p] |
|---|---|---|
| 0 | 1 | a |
| 1 | 1 | b |
| 2 | 2 | b |
| 3 | 2 | c |
| 4 | 2 | c |
| 5 | 3 | c |

### 5. Complexity.

Time: O(n) - I iterated through the array once. The if conditions take only a constant space. 

Space: O(1) - I used only two variables – p and i. 

### 6. Edge cases.

Since the loop may continue even after p equals the length of the string S, we should check the value of p at the beginning of every iteration.

### 7. Attempts and mistakes

On my first attempt, I didn't check whether p equals the length of the second string. So, it failed when s had no elements or when p reached its length before t reached its last index.
