# 1456. Maximum Number of Vowels in a Substring of Given Length  Medium   Sliding Window 

Accepted code (language: Python 3) 

```python
class Solution(object): 

    def maxVowels(self, s, k): 

        """ 

        :type s: str 

        :type k: int 

        :rtype: int 

        """ 

        vowels={"a","e","i","o","u"} 

        c=0 

        for i in range(k): 

            if s[i] in vowels: 

                c+=1 

        max_vowels=c 

        for i in range(k,len(s)): 

            if s[i] in vowels: 

                c+=1 

            if s[i-k] in vowels: 

                c-=1 

            if c>max_vowels: 

                max_vowels=c 

        return max_vowels      

 

         

## Proof: 


![Uploading image.png…]()


 

### 1. Problem in my own words.

Given an array and an integer k, return the maximum number of vowels present in any substring of length k in the array 

### 2. Key idea/pattern.

I used a fixed-size sliding window. First, store the vowels in a set so that lookup will only take O(1) time. Then count the number of vowels in the first subarray of length k. Next iterate through the array starting from k and add elements to and subtract elements from the sliding window continuously and check whether each element is in the vowels set. Keep track of the maximum number of vowels present and return that at the end. 

### 3. Step-by-step approach.

1. Create a vowels set and store the English  lowercase vowels in it. 

2. Set the count variable c to 0  

3. Iterate through the array from 0 to k and count the number of vowels present. This forms the sliding window with size k. 

 

4. Set the max_vowels variable to c 

5. Iterate through the array starting from k and check if each element is in vowels set 

6. If so, increment c by 1 

7. Check if the first element in the sliding window is a vowel, if so decrement c by 1 

8. If c is greater than max_vowels, set max_vowels to c  

9. return max_vowels 

### 4. Walkthrough.

s = "abciiidef", k = 3 

vowels={"a","e","i","o","u"} 

c=0 

 

| i | S[i] | c |
|---|---|---|
| 0 | a | 1 |
| 1 | b | 1 |
| 2 | c | 1 |

Max_vowels=1 

| i | S[i] | S[i-k] | c | Max_vowels |
|---|---|---|---|---|
| 3 | i | a | 1 | 1 |
| 4 | i | b | 2 | 2 |
| 5 | i | c | 3 | 3 |
| 6 | d | i | 2 | 3 |
| 7 | e | i | 2 | 3 |
| 8 | f | i | 0 | 3 |

Return max_vowels 

 

### 5. Complexity.

Time: O(n) - I iterated through the loop once. Set look ups take constant time, O(1). 

Space: O(1) - The vowels set always contains 5 elements, so it takes constant space. Other than that, I only used a few variables: c, i, and max_vowels. 

### 6. Edge cases.

max_vowels should be checked and updated at the end of each iteration to account for the last window. 

### 7. Attempts and mistakes

On my first version, I used a string instead of a set to store the English letter vowels. That makes the look ups take O(n) time and makes the solution slower
