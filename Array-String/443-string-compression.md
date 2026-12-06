# 443. String Compression  Medium   Array / String  

## Accepted code (language: Python 3) 

```python
class Solution(object): 

    def compress(self, chars): 

        """ 

        :type chars: List[str] 

        :rtype: int 

        """ 

        lenn=1 

        start=0 

        for i in range(len(chars)): 

            if i<len(chars)-1 and chars[i]==chars[i+1]: 

                lenn+=1 

            else: 

                chars[start]=chars[i] 

                if lenn==1: 

                    start=start+1 

                elif lenn>9: 

                    x=str(lenn) 

                    for j in range(len(x)): 

                        chars[start+1]=x[j] 

                        start+=1 

                    start+=1 

                else:  

                    chars[start+1]=str(lenn) 

                    start=start+2 

                lenn=1 

         

        return start 

   

      

## Proof:

<img width="681" height="508" alt="image" src="https://github.com/user-attachments/assets/aa065583-e00d-4e2f-bcc7-6269600fc8df" />


### 1. Problem in my own words.

Given array, modify it in such a way that, for each group of consecutive repeating characters, if the length of the group is 1, append just the character. otherwise, append the character followed by the length of the group. Return the length of the modified array.  

### 2. Key idea/pattern.   

I iterated through the array and used two variables - one for counting the length of each character group and the other (start) for the position of my next character. 

Then, when I reached a different character, if the counted length of the previous character group was one, I will just modify the position marked by start to be that character and increment start by one. 

If the length was more than one, I would modify the position next to start to the length of the character group and update start to be the position for the next character.  

If the length is greater than 9, I will store each digit separately and keep updating start.  

### 3. Step-by-step approach.

1.initialize a lenn variable to 1 

2\. Initialize a start variable to 0 

3. Iterate through the array and check if the current character is equal to the next character in the array. 

4. If so, increment the lenn variable by one. 

5. Otherwise, set the position marked by start to the current character and check the value of the length. 

6. If the value of the length is one, increment the start variable by one 

7\. or if its greater than 9, set an x variable to string of the length and iterate through that string by continuously modifying the position next the start to that character and increment start by one till the end of x's length. 

8\. otherwise, change the position next to start to the string of the length and increment start by two. 

9. At the end of each iteration, set the lenn variable to one 

10. After the loop, return start – which is the length of the modifies list   

### 4. Walkthrough.

chars = ["a","a","b","b","c","c","c"] 

Lenn=1 

Start=0 

| i | Char[i+1] | lenn | start | chars |
|---|---|---|---|---|
| 0 | a | 2 | 0 | ["a","a","b","b","c","c","c"] |
| 1 | b | 1 | 2 | ["a","2","b","b","c","c","c"] |
| 2 | b | 2 | 2 | ["a","2","b","b","c","c","c"] |
| 3 | c | 1 | 4 | ["a","2","b","2","c","c","c"] |
| 4 | c | 2 | 4 | ["a","2","b","2","c","c","c"] |
| 5 | c | 3 | 4 | ["a","2","b","2","c","c","c"] |
| 6 | - | 1 | 6 | ["a","2","b","2","c","3","c"] |

Return s 

### 5. Complexity.

Time: O(n) - I iterate through the array once. When a consecutive repeating character has a length greater than 9, i iterated through the string of that digit. In that case it might make the time O(n+k), but the overall complexity is still linear. 

Space: O(1) - I modified the array in place. I used only a few variables – lenn, start and x 

### 6. Edge cases.&#xA0;The solution works by comparing the current elemnt with the next character. So if its the last character, it has nothing to compare it with so we need to check i at first

### 7. Attempts and mistakes

On my first version, I didnt consider the fact that when the length of teh repeating characters exceed 9, I had to put the digits individually which created a mistake, I also started the length count from 0 and didnt check the last character, which makes an array go out of bound error.  

I improved this by considering teh length of teh character to already be counted and start lenn from one and all teh iterations run to count for the next character
