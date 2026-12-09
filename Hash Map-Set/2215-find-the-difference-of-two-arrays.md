# 2215. Find the Difference of Two Arrays   Easy   Hash map/Set

Accepted code (language: Python 3)

```python
class Solution(object): 

    def findDifference(self, nums1, nums2): 

        """ 

        :type nums1: List[int] 

        :type nums2: List[int] 

        :rtype: List[List[int]] 

        """ 

        s1=set(nums1) 

        s2=set(nums2) 

        answer=[] 

        l=[] 

        for i in s1: 

            if i not in s2: 

                l.append(i) 

        answer.append(l) 

        l=[] 

        for i in s2: 

            if i not in s1: 

                l.append(i) 

        answer.append(l) 

        return answer 

             

Proof: 
![Uploading image.png…]()


## 1. Problem in my own words.

Given two arrays, return a list that consists of two lists - one with the elements that appear in the first array but not  the second, and the other elements that appear in the second array but not the first. 

## 2. Key idea/pattern.

I used two sets to store the given arrays so that lookups would take a constant time. I iterated through both arrays separately and checked whether the current element existed in the set of the other array and appended it to the answer only if it did not. 

## 3. Step-by-step approach.

1. Change both arrays in to set and store them in s1 and s2. 

2. Create lsum variable and set it to 0. 

3. create an answer and an l lists. 

4. iterate through s1 and append the elements into l if they donot exist in s2. 

5. After the loop append l into answer and make l empty 

6.  iterate through s2 and append the elements into l if they donot exist in s1. 

7. After the loop append l into answer 

8. return answer 

## 4. Walkthrough.

```text
nums1 = [1,2,3], nums2 = [2,4,6] 

S1={1,2,3} 

S2={2,4,6} 

L=[]        answer=[] 

i

l

1

[1]

2

[1]

3

[1,3]

Answer=[[1.3]]

i

l

2

[]

4

[4]

6

[4,6]

Answer=[[1.3],[4,6]]

Return answer
```

## 5. Complexity.

Time: O(n+m) - changing the arrays into set takes O(n+m) time. I used two for loops O(n) and O(m),  so the total time complexity is O(n+m) 

Space: O(n+m) -  I created two sets - O(n+m), and a temporary list l - O(n+m), which makes the overall space complexity O(n+m) 

## 6. Edge cases.

After the first loop, once l is appended to answer, the l list must be reset. 

Even if the arrays contain duplicate elements, the answer should contain only distinct elements. Therefore, I iterate through the sets instead of the original lists. 

## 7. Attempts and mistakes

On my first version, I iterated through the lists, not the sets. That causes the duplicate elements to be appended
