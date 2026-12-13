# 2390. Removing Stars From a String   Easy  Stack

**Accepted code (language: Python 3)**

```python
class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """

        ans = []
        for i in s:
            if i == "*":
                ans.pop()
            else:
                ans.append(i)

        return "".join(ans)
```

## Proof

<img width="662" height="416" alt="image" src="https://github.com/user-attachments/assets/de6d440e-c4dc-46a8-bd83-84178a800020" />


### 1. Problem in my own words.

Given a string, remove each star and the non-star character just before it.

### 2. Key idea/pattern.

I created an empty list to store the answer. Then I iterated through the string and if the current character was a star, I popped an element from the answer. Otherwise append the character to answer. Lastly, I converted the list to a string.

### 3. Step-by-step approach.

1. Create an empty list `ans`.
2. Iterate through the string.
3. If the current element is a star, pop an element from `ans`.
4. Otherwise, append the element to `ans`.
5. Convert `ans` to a string and return it.

### 4. Walkthrough.

```python
s = "leet**cod*e"
ans = []
```

| i | ans |
|---|---|
| l | [l] |
| e | [l,e] |
| e | [l,e,e] |
| t | [l,e,e,t] |
| * | [l,e,e] |
| * | [l,e] |
| c | [l,e,c] |
| o | [l,e,c,o] |
| d | [l,e,c,o,d] |
| * | [l,e,c,o] |
| e | [l,e,c,o,e] |

**Return `"".join(ans)`**

### 5. Complexity.

**Time: O(n)** - I iterated through the string once which takes O(n). Appending and popping takes O(1). Converting the list to string takes O(n).

**Space: O(n)** - I created a list `ans`.

### 6. Edge cases.

- A star cannot appear at the beginning under the problem constraints, since every star has a non-star character before it.
- If the string contains consecutive stars, each star pops the most recently appended character.

### 7. Attempts and mistakes.

On my first version, I used a string `ans` instead of a list. Instead of popping, I sliced the string up to the last element. The approach worked, but it was slow because it created a new string every time.
