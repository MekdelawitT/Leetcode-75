# 394. Decode String    Medium   Stack

Accepted code (language: Python 3)

```python
class Solution(object):

    def decodeString(self, s):

        """
        :type s: str
        :rtype: str
        """

        stack=[]
        l=""

        for i in range(len(s)):

            if s[i]=="]":

                l=""

                while stack and stack[-1]!="[":
                    l=stack.pop()+l

                stack.pop()
                x=""

                while stack and stack[-1].isdigit():
                    x=stack.pop()+x

                l=l*int(x)
                stack.append(l)

            else:
                stack.append(s[i])

        return "".join(stack)
```

Proof:
<img width="649" height="373" alt="image" src="https://github.com/user-attachments/assets/6ecf58a7-5a0f-4057-8935-0afc4d3307af" />


## 1. Problem in my own words.

Given an encoded string in the form k[encoded string], decode it by multiplying the string inside the bracket k times.

## 2. Key idea/pattern.

I used a stack. I iterated through the string and appended to the stack whenever the current element is not a closing bracket. If the current element was a closing bracket, I created a new string and added the popped elements to the beginning of that string until an opening bracket appeared. After removing the opening bracket, I created another string x and added the popped elements to its beginning while they were digits – this represents the k integer. Then I appended int(x) times the string to the stack and continued the process

## 3. Step-by-step approach.

1. Create an empty list stack and an empty string l.

2. Iterate through the string.

3. If the current element is a closing bracket, set l to an empty string.

   While stack has elements in it and the last element is not an opening bracket, pop the last element and add it to the beginning of l.

   Pop the opening bracket.

   Create an empty string x, and while stack has elements in it and the last element is a digit, pop the last element and add it to the beginning of x.

   update l to "l" times int(x) and append it to stack.

4. Otherwise, append the current element to stack.

5. change stack to string and return it

## 4. Walkthrough.

s = "3[a]2[bc]"

stack=[]

| i | S[i] | x | l | stack |
| - | - | - | - | - |
| 0 | 3 | - | "" | ["3"] |
| 1 | [ | - | "" | ["3", "["] |
| 2 | a | - | "" | ["3", "[", "a"] |
| 3 | ] | "3" | "aaa" | ["aaa"] |
| 4 | 2 | "3" | "aaa" | ["aaa", "2"] |
| 5 | [ | "3" | "aaa" | ["aaa", "2", "["] |
| 6 | b | "3" | "aaa" | ["aaa", "2", "[", "b"] |
| 7 | c | "3" | "aaa" | ["aaa", "2", "[", "b", "c"] |
| 8 | ] | "2" | "bcbc" | ["aaa", "bcbc"] |

Return "".join(stack)

## 5. Complexity.

Time: O(n*m) - Where n is the length of the encoded string  and m is the length of the decoded string. I iterated through the array once which takes O(n). However, adding elements to the beginning of l, copies the previous elements of l into a new string which takes time.  Joining the stack to form the decoded string takes O(m).

Space: O(n+m) - Where n is the length of the encoded string  and m is the length of the decoded string. I created a stack that stored the encoded and decoded strings. The temporary variables l and x also store strings.

## 6. Edge cases.

If k has more than one digit, i kept adding the digit to the beginning of x. and letter change x to integer.

Since all elements of the string are appended to stack, even if there are letters outside a bracket, they remain in stack.

## 7. Attempts and mistakes.

On my first attempt, I used a stack and kept the decoded string in l. However, I didn't consider the fact that popping the digits and adding them to the end of x reverses the number. Also, keeping l outside the stack made it difficult to handle nested brackets and keep the letters in the correct order.

On another attempt, I used separate stacks for numbers, letters, and brackets. Which makes the problem more complicated
.
