# 1207. Unique Number of Occurrences   Easy   Hash map/set

**Accepted code (language: Python 3)**

```python
class Solution(object):

    def uniqueOccurrences(self, arr):

        """
        :type arr: List[int]
        :rtype: bool
        """

        dic={}

        for i in arr:

            if i not in dic:

                dic[i]=0

            dic[i]+=1

        s=set(dic.values())

        return len(dic)==len(s)
```

---

# Proof
<img width="682" height="455" alt="image" src="https://github.com/user-attachments/assets/2d4765e1-f948-4db9-b6ac-117e929c78a5" />


### 1. Problem in my own words

Given an array, return True if all elements in the array have different frequencies. Else, return False

### 2. Key idea/pattern

I used a hash map and stored all the elements as the keys and their frequencies as values. Then I created a set of from the dictionary values and compared the length of the dictionary values with the length of the set. If the lengths are not equal, it means there are a duplicate frequencies in the values

### 3. Step-by-step approach

1. Create an empty dictionary dic.
2. Iterate through the array and check if the current element doesnot exist as a key in dic. If so, set the current element as a key and give it a value of 0
3. increment the value of the value of the current element in dic by 1
4. create a set s and store the dictionary dic values by converting them to set
5.Compare the lengths of the dictionary and the set and return the answer.

### 4. Walkthrough

```python
arr = [1,2,2,1,1,3]

dic={}
```

| i | dic |
|---|---|
| 1 | {1:1} |
| 2 | {1:1, 2:1} |
| 2 | {1:1, 2:2} |
| 1 | {1:2, 2:2} |
| 1 | {1:3, 2:2} |
| 3 | {1:3, 2:2, 3:1} |

Len(dic)=3

Len(set(dic.values())=3

Return len(dic)==len(set(dic.values()))

### 5. Complexity

**Time:** O(n) - I iterated through the array once. Changing the dictionary values to set also takes O(n) which makes the time complexity O(2n). But the overall time complexity is still O(n)

**Space:** O(n) - I created a dictionary and a set each takes O(n), that makes the time complexity O(2n). This simplifies to O(n).

### 6. Edge cases

- When all elements are identical, their frequency is still unique.
- When all elements are different, they all have the same frequency so the result should be False

### 7. Attempts and mistakes

No major mistakes. My initial approach was to use a dictionary to count the frequencies then compare the length of the dictionary with the length of the set of the dictionary values.
