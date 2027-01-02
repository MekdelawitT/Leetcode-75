# 17. Letter Combinations of a Phone Number — Medium — Backtracking

## Accepted code (language: Python)

```python
class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        ans=[]
        dic={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxzy"}
        self.path=""
        def backtrack(start):
            if len(self.path)==len(digits):
                ans.append(self.path)
                return
            for i in dic[digits[start]]:
                self.path+=i
                backtrack(start+1)
                self.path=self.path[:-1]

        backtrack(0)
        return ans
```

## Proof:

<img width="661" height="375" alt="image" src="https://github.com/user-attachments/assets/2a20e921-1157-4f08-8dd4-6e897a9c96a3" />


### 1. Problem in my own words.

Given a string of digits from 2 to 9, return all the possible combinations of the letters each digit represents.

### 2. Key idea/pattern.

I created a dictionary with the digits as keys and the letters they represent as values. Then I used a recursive function and for each letter of the current digit, I appended it onto self.path and called the function for the next digit. After the function call, I removed the last letter I added.

Each time the lengths of self.path and digits are equal, I appended self.path to ans.

### 3. Step-by-step approach.

1. Create an empty list ans to store the answer.
2. Create a dictionary dic and store the digits and their letters.
3. Create self.path and set it to an empty string.
4. Create a recursive function backtrack that takes start as a parameter.
5. If the lengths of self.path and digits are equal, append self.path to ans and return.
6. Loop through the letters of the first digit.
7. At each iteration append i onto self.path and call the function by passing start+1.
8. Remove the last letter from self.path.
9. Outside the function call the function by passing 0.
10. Return ans.

### 4. Walkthrough.

digits = "23"

dic["2"]="abc", dic["3"]="def"

ans=[]

1. a, append ad, ae and af to ans.
2. b, append bd, be and bf to ans.
3. c, append cd, ce and cf to ans.

Return ["ad","ae","af","bd","be","bf","cd","ce","cf"].

### 5. Complexity.

**Time: O(n × 4ⁿ)** - Where n is the length of digits. Each digit represents at most 4 letters so I have upto 4ⁿ combinations. Each time I am slicing self.path, I am creating a new string which takes O(n) time.

**Space: O(n × 4ⁿ)** - I created a list ans to store all the combinations. I also used a recursive function and created a string self.path which take O(n) space.

### 6. Edge cases.

- If the length of digits is 1, return the letters of that particular digit.

### 7. Attempts and mistakes.

On my first attempt, I appended all the letters of the given digits onto one string. I also created a dictionary with the letters as keys and the digits as values and used a set to avoid taking two letters from the same digit.
