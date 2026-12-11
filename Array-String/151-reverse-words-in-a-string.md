151. Reverse Words in a String  Medium   Array / String

Accepted code (language: Python 3)

```python
class Solution(object): 

    def reverseWords(self, s): 

        """ 

        :type s: str 

        :rtype: str 

        """ 

        l=[] 

        i=0 

        while i<len(s): 

            if ord(s[i])!=32: 

                start=i 

                while i<len(s) and ord(s[i])!=32: 

                    i+=1 

                l.append(s[start:i]) 

            else: 

                i+=1 

        l. reverse() 

        return " ".join(l) 
```





Proof:
<img width="661" height="439" alt="image" src="https://github.com/user-attachments/assets/ed64059c-a289-4764-a9da-83eab9dae243" />



1. Problem in my own words. Given a string s, return a string that contains the reversed words of the original string. The result shouldnt contain leading or trailing spaces or multiple spaces between words

2. Key idea/pattern.  I used a while loop to iterate through the string to identify each word, then append the words in a list. After the loop ends, reverse the list and use  "  ".join()  to  combine the words into a new string with a single space between them

3. Step-by-step approach.

4. Create an empty list l to store the words.

5. initialize i to 0

6. Iterate through the string and check whether an element is a space, by comparing its ASCII value. if so, increment i by 1

7. Otherwise, take the current i value as a start and iterate through the string till another space occurs keep incrementing i too

8. Then append the substring from start to i to l.

9. reverse the list l

10. join the elements of l to form a string and return the result



1. Walkthrough.

s = "the sky is blue"

i=0

| i  | start | s[i] | i after the second while loop | l                            |
| -- | ----- | ---- | ----------------------------- | ---------------------------- |
| 0  | 0     | t    | 3                             | ["the"]                      |
| 3  | 0     | " "  | -                             | ["the"]                      |
| 4  | 4     | s    | 7                             | ["the", "sky"]               |
| 7  | 4     | " "  | -                             | ["the", "sky"]               |
| 8  | 8     | i    | 10                            | ["the", "sky", "is"]         |
| 10 | 8     | " "  | -                             | ["the", "sky", "is"]         |
| 11 | 11    | b    | 15                            | ["the", "sky", "is", "blue"] |

L=["blue", "is", "the", "sky"]



5. Complexity.

Time: O(n) - the while loop traverses the string once even though there is another while loop inside it. Reversing the list and joining its elements to form final string takes O(n) time. So the overall complexity becomes O(n).

Space: O(n) -  the list stores all the words- takes a space less than O(n). The final string takes a space equal to the length of the original string.

6. Edge cases.

If a string contains leading or trailing spaces or multiple spaces, the solution will ignore them. It will only append non-space characters. 

7. Attempts and mistakes

On my first version, i initiated the start variable to 0, and iterate through the string  until i find a space. Then I appended the substring from start to the current i to l and update start to i+1, This attempt failed because it didnt consider the fact that the string may contain leading, trailing or multiple zeroes.
