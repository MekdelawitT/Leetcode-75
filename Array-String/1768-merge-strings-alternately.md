# 1768. Merge Strings Alternately — Easy — Array / String

**Accepted code (language: Python 3)**

```python
class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        ans=""
        for i in range(min(len(word1),len(word2))):
            ans+=word1[i]+word2[i]
        i+=1
        if i<len(word1):
            ans+=word1[i:len(word1)] 
        elif i<len(word2):
            ans+=word2[i:len(word2)] 
        return ans
```

**Proof:**  

<img width="684" height="541" alt="image" src="https://github.com/user-attachments/assets/c01a5cf6-825e-4daf-837b-b7a56c5308c9" />

## 1. Problem in my own words.

Given two strings, return a merged string by adding the letters alternatively. If one string is longer the other add the remaining letters onto the end of the merged string.

## 2. Key idea/pattern.

I need to iterate through both strings for the minimum length of the two strings. I then append the letter from the first word followed by the letter from the second word iteratively. At the end if one string still has letters left, I will append those letters to my answer

## 3. Step-by-step approach.

1. Create an empty string 'ans' for the merged string
2. loop through both strings for the minimum length of the two strings
3. At each iteration append the letter from the first word then the letter from the second word onto ans
4. after the loop, increment i by 1
5. check if i is lessthan the length of the first word, if so, append the remaining letters of the first word onto ans
6. if not check if i is lessthan the length of the second word, if so, append the remaining letters of the second word onto ans
7. return ans – the merged string

## 4. Walkthrough.

word1 = "abc", word2 = "pqr"

| i | Word1[i] | Word2[i] | ans |
|---|---|---|---|
| 0 | a | p | "ap" |
| 1 | b | q | "apbq" |
| 2 | c | r | "apbqcr" |

## 5. Complexity.

**Time:** O(n) - I iterate through the loop once for the minimum length of the two strings n. Also adding the remaining letters takes time but the time complexity remains linear.

**Space:** O(n+m): if n and m are the size of the two strings, since i created another string 'ans' where i placed the alternatively merged letters.

## 6. Edge cases.

If one string is longer than the other there is an 'if' condition after the loop which adds the remaining letters of the string to the answer.

## 7. Attempts and mistakes

My first version used two variables - pointer 1 and pointer 2 for the two strings respectively. It was accepted but slow and uses more space, so I used only one pointer 'i' to iterate through both strings. After that, I also forgot to increment 'i' by one after the loop which led the last letter to be appended again
