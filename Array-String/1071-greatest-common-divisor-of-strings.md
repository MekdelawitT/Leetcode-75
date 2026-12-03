**1071.   Greatest Common** **Divisor of** **Strings**  **Easy** **Array/Strings**

**Accepted code** (language: Python 3)

`class``   ``Solution``(``object``):`

`      ``def``   ``gcdOfStrings``(``self`` ,  ``str1`` ,  ``str2``):`

`          ``"""`

`        :type str1: str`

`        :type str2: str`

`        :rtype: str`

`        """`

`        l1=``len``(str1)`

`        l2=``len``(str2)`

`        gcd=``1`

`          ``for``  i  ``in``   ``range``(``2``,``min``(l1,l2)+``1``):`

`              ``if``  l1%i== ``0``   ``and``  l2%i== ``0``:`

`                gcd=i`

`          ``if``  str1[:gcd]!=str2[:gcd]: `

`              ``return``   ``""`

`        s=str1[:gcd]`

`          ``if``  s*( ``len`` (str1)//gcd)==str1  ``and``  s*( ``len``(str2)//gcd)==str2:`

`              ``return``  s `

`          ``return``   ``""`

**Proof:** 

<img width="681" height="499" alt="image" src="https://github.com/user-attachments/assets/7c440178-ba62-4f7f-b38c-aa618814f2b3" />

**1. Problem in my own words**. Given two strings, return the greatest common divisor string of those two strings.

**2. Key** **idea/pattern.**  First, I need to find the GCD of the lengths of the two strings. Then check if the prefixes of the strings upto GCD length are equal. If they are not, return an empty string and if they are, hold the value as the answer and check whether concatenating the answer gives both strings. 

**3. Step-by-step approach.**

1. Create variables l1 and l2 to store the lengths of the two strings respectively

2. initialize a variable gcd to 1, since the GCD of two positive numbers cannot be less than 1

3. Loop from 2 to the minimum length of the two strings to find the GCD

4. If a number which can divide both lengths is found, update the gcd to the number.

5. Check if the prefixes of the two strings upto GCD lengths are equal or not. If they are not return an empty string

6. initialize another variable 's' to the prefix of one of the strings upto the GCD length

7. Check whether concatenating  's' can give both strings. If so return 's' else return an empty string

**4. Walkthrough.**

`str1 = "ABCABC", str2 = "ABC"`

`L1= 6`

`L2=3`

`Gcd=1`

| `variable` | `value` | `result` |
| --- | --- | --- |
| `i` | `2` | `Gcd``=2 – both l1 and l2 are divisible by 2` |
| `i` | `3` | `Gcd=3` |
Str1[:gcd]="ABC"

Str2[:gcd]="ABC"

S="abc"

| `variable` | `value` | `result` |
| --- | --- | --- |
| `s*(``len``(str1)//gcd)` | `"ABCABC"` | `It is equal to str1` |
| `s * (len(str2)//gcd)` | `"ABC"` | `It is equal to str``2 ,``  return s ` |
**5. Complexity.**

Time: O(n+m) - I iterate through a loop once for the GCD of the lengths of the two strings n. Checking the prefixes of the strings and concatenating  's' to check if it constructs both strings takes O(n+m) time.

Space: O(n+m): The concatenated strings used to check if  's' gives both strings take O(n+m) space. I also created a new string 's' for the prefixes.

**6. Edge cases.**

I included the minimum of both lengths in the search for GCD, in case the GCD of the two numbers is the minimum number.

**7. Attempts and mistakes**

My first wrong submission approach was to start with the shorter string and check if the prefix of the longer string matched the shorter string. Then, I continuously compare the longer string in chunks with the candidate length. If a mismatch occurred, I removed the last character from the smaller string and checked again.

However, my mistake was that I only checked whether the candidate could construct the longer string. I didnt check whether it could also construct the original shorter string. Even if I fixed that by checking if the candidate can form the original shorter string by concatenating, since the approach involves constant removing and checking the time complexity will be greater.
