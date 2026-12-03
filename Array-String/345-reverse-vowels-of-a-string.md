345. Reverse Vowels of a String  Easy   Array / String  

Accepted code (language: Python 3) 

class Solution(object): 

    def reverseVowels(self, s): 

        """ 

        :type s: str 

        :rtype: str 

        """ 

        vowelSet={"a","e","i","o","u","A","E","I","O","U"} 

        p=len(s)-1 

        ans="" 

        for i in range(len(s)): 

            if s[i]in vowelSet: 

                while s[p] not in vowelSet: 

                    p-=1 

                ans+=s[p] 

                p-=1 

            else: 

                ans+=s[i] 

        return ans 

         

      

Proof:  
 <img width="684" height="470" alt="image" src="https://github.com/user-attachments/assets/ac1de23c-8a0f-4a06-8db8-8965e05ef8a6" />

 

1. Problem in my own words. Given a string s, reverse all the vowels in the string and return it. 

2. Key idea/pattern.  I used a set consisting of all the vowels - uppercase and lowercase  so that searching would take a constant time. Then using two pointers, from the left and right,  i iterate through the string, and build a new string by appending a right-side vowel to the answer for each left-side vowel, While keeping the constants unchanged. 

3. Step-by-step approach. 

1. Create a vowelSet set for all the uppercase and lowercase vowels 

2. create the right pointer. 

3. create an empty string to store the result. 

 4. iterate through the string  and check if s[i] is in vowelset or not 

4. if so, find a vowel from the right side and add it to the answer. Otherwise, add it directly to the answer 

5.  decrement the right side pointer by 1 

6. After the loop return the answer 

4. Walkthrough. 

s = "IceCreAm" 

P=7 

i 

S[i] 

P before the iteration 

P after the iteration 

ans 

0 

I 

7 

5 

"A" 

1 

c 

5 

5 

"Ac" 

2 

e 

5 

4 

"Ace" 

3 

C 

4 

4 

"AceC" 

4 

r 

4 

4 

"AceCr" 

5 

e 

4 

1 

"AceCre" 

6 

A 

1 

-1 

"AceCreI" 

7 

m 

-1 

-1 

"AceCreIm" 

 

Return ans 

 

5. Complexity. 

Time: O(n) - the for loop traverses the string once. There is also a while loop for the right pointer but it also traverses once to the left.  the set lookups take O(1) time. 

Space: O(1): I created a string ans which can be equal to the length of the given string. Vowel_set contains constant number of elements so it takes constant space.  

6. Edge cases. 

After I found a vowel on the right side, i shall decrement the right pointer, so that it wont consider the same vowel again. 

Since the string contains both uppercase and lowercase letters the vowel_set shall contain both letters 

7. Attempts and mistakes 

On my first version I didnt decrement the right pointer after finding a right side vowel, which led to appending the same vowel repeatedly.
