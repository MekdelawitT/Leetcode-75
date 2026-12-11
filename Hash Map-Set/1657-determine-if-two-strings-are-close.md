# 1657. Determine if Two Strings Are Close    Medium    Hash Map/Set

**Accepted code (language: Python 3)**

```python
class Solution(object):

    def closeStrings(self, word1, word2):

        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """

        dic1={}

        for i in word1:

            if i not in dic1:
                dic1[i]=0

            dic1[i]+=1

        dic2={}

        for i in word2:

            if i not in dic1:
                return False

            if i not in dic2:
                dic2[i]=0

            dic2[i]+=1


        if dic1==dic2:
            return True

        if sorted(dic1.values())==sorted(dic2.values()):
            return True

        return False
```

## Proof
<img width="691" height="433" alt="image" src="https://github.com/user-attachments/assets/e4af4c28-9a86-4866-b316-f0c99bf32332" />


**1. Problem in my own words.**

Given two strings, return True if swapping any two characters in one string can give the other string or replacing all occurrences of one character with another  and vice versa  can produce the other string. Otherise return False

**2. Key idea/pattern.**

I used two hash map and stored all the elements as the keys and their frequencies as values for both strings in different dictionaries. Then compare the dictionaries and return True if they are equal, because this tells the strings only differ in orderings.

Otherwise, sort the two dictionary values and compare them. If they are equal, it means changing one element completely with the other can produce the other string, so return True. If both conditions are false return False

**3. Step-by-step approach.**

1. Create an empty dictionary dic1.

2. Iterate through the first string and check if the current element doesnot exist as a key in dic1. If so, set the current element as a key and give it a value of 0

3. increment the current element's value in dic1 by 1

4. Create an empty dictionary dic2.

5. Iterate through the second string and check if the current element is in the first dictionary. If not, it means the two strings contain different elements so return False.

6. Check if the current element doesnot exist as a key in dic2. If so, set the current element as a key and give it a value of 0

7. increment the current element's value in dic2 by 1

8. Compare the two dictionaries. If they are equal return True.

9. Otherwise, compare the sorted versions of the values of the two dictionaries. If they are equal return True.

10. If both conditions are false, return False

**4. Walkthrough.**

word1 = "abc", word2 = "bca"

dic1={}

| i | dic1 |
|---|---|
| a | {a:1} |
| b | {a:1, b:1} |
| c | {a:1, b:1, c:1} |

dic2={}

| i | dic2 |
|---|---|
| b | {b:1} |
| c | {c:1, b:1} |
| a | {a:1, b:1, c:1} |

Dic1=dic2

Return True

**5. Complexity.**

Time: O(nlogn +mlogm) - I iterated through both strings which takes O(n+m). Comparing the two dictionaries take O(n). Then sorting the two dic is O(nlogn)+O(mlogm). So the overall complexity becomes O(nlogn +mlogm).

Space: O(n+m) - I created two dictionaries to store the elements of the strings.

**6. Edge cases.**

If one of the strings contains a character that does not exist in the other string, the solution shall return False early.

**7. Attempts and mistakes**

On my first version, I also compared the keys of the two dictionaries to check whether they contained different elements. However, dictionary key comparison requires converting the keys into sets rather than just sorting them. So instead, I started checking this inside the loop of the second string
