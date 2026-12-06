# 1679. Max Number of K-Sum Pairs  Medium   Two Pointers

Accepted code (language: Python 3)

```python
class Solution(object): 

    def maxOperations(self, nums, k): 

        """ 

        :type nums: List[int] 

        :type k: int 

        :rtype: int 

        """ 

        operation_num=0 

        dic={} 

        for i in nums: 

            if i>k: 

                continue 

            if i not in dic: 

                dic[i]=0 

            dic[i]+=1 

        for i in nums: 

            if k-i in dic and dic[i]>0: 

                dic[i]-=1 

                if dic[k-i]>0: 

                    operation_num+=1 

                    dic[k-i]-=1 

                 

        return operation_num
```

Proof:

<img width="663" height="423" alt="image" src="https://github.com/user-attachments/assets/94996e26-19b2-4869-aab6-821e5daf6658" />


## 1. Problem in my own words.

Given an array and an integer, return the maximum number of pairs formed by the array such that the sum of each pair equals the integer.

## 2. Key idea/pattern.

I used a hash map. First, I inserted the values in the array to the hashmap with their frequency as a value. Then I iterated through the array and checked if the given integer minus the current number exists in the dictionary and if both the current number and the subtracted value have a positive dictionary value. If so, it means I found a pair, so I increased the operation count and decreased the frequency of both numbers.

## 3. Step-by-step approach.

1. Initialize an operation_num variable to 0

2. Create a dictionary dic

3. Iterate through the array and if a value exceeds the given integer continue.

4.Otherwise, if the value does not exist in dic, set dic[value] to 0

5. Increment the frequency of the current value in the dictionary by 1.

6. iterate through the array again and check if the given integer minus the current value exists in the dictionary and if the frequency of the current number is positive. If so, check if the frequency of the difference is also positive. If both conditions are true, increment operation_num by one and decrement the frequencies of both values by one.

7. After the loop, return operation_num

## 4. Walkthrough.

nums = [1,2,3,4], k = 5

Dic={1:1,2:1,3:1,4:1}

| i | K-i | Dic[i] | Dic[k-i] | Operation_num |
|---|---|---|---|---|
| 1 | 4 | 1 | 1 | 1 |
| 2 | 3 | 1 | 1 | 2 |
| 3 | 2 | 0 | 0 | 2 |
| 4 | 1 | 0 | 0 | 2 |

Return operation_num

## 5. Complexity.

Time: O(n) - I used two for loops that iterate through the array once. Each takes O(n) time. Moreover, the dictionary lookups take a constant time. So the overall complexity becomes O(n).

Space: O(n) - I used a dictionary to store the values of the array and their frequencies.

## 6. Edge cases.

There may be two equal numbers in the array that add up to the given integer, so we should decrement the frequency of the current number before checking the frequency of the difference between the number and the given integer. This prevents us from using the same number twice.

## 7. Attempts and mistakes

On my first attempt, I first sorted the array then used two pointers - one from the left and the other from the right. Then if I found two numbers that sum up to the given integer, I moved both pointers towards each other. If the sum of the two numbers was greater than the given integer, I decremented the right pointer. Otherwise, I incremented the left pointer. This approach works fine, but takes O(n log n) time since I started by sorting the array.
