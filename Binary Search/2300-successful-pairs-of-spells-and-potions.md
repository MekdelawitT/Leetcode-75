# 2300. Successful Pairs of Spells and Potions — Medium — Binary Search

## Accepted code (language: Python)

```python
class Solution(object):
    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        potions.sort()
        pairs=[0]*len(spells)

        for i in range(len(spells)):
            l=0
            r=len(potions)

            while l<r:
                mid=(r+l)//2

                if potions[mid]*spells[i]>=success:
                    r=mid
                else:
                    l=mid+1

            pairs[i]=len(potions)-l

        return pairs
```

## Proof:

![Uploading image.png…]()


### 1. Problem in my own words.

Given two lists spells and potions and a value success, return the number of potions that give a product greater than or equal to success when multiplied by spell for each spell.

### 2. Key idea/pattern.

I first sorted potions. I then iterated through spells and for each spell I initialized l and r to 0 and the length of potions respectively. As long as l is less than r, I checked if the product of the middle element of potions and the current spell is greater than or equal to success. If so, I assigned mid to r. Otherwise I assigned mid+1 to l.

After the while loop, I subtracted l from the length of potions and assigned the value to pairs[i].

### 3. Step-by-step approach.

1. Sort potions in increasing order.
2. Create a list pairs of size len(spells) and initialize all its elements to 0.
3. Iterate through a loop for the length of spells.
4. At each iteration initialize l and r to 0 and len(potions) respectively.
5. As long as l is less than r, calculate (r+l)//2 and store it in mid.
6. If potions[mid]*spells[i] is greater than or equal to success, assign mid to r. Otherwise assign mid+1 to l.
7. After the while loop assign len(potions)-l to pairs[i].
8. Return pairs.

### 4. Walkthrough.

spells = [5,1,3], potions = [1,2,3,4,5], success = 7

pairs=[0,0,0]

1. i=0, spells[i]=5, l=1, pairs[0]=5-1=4.
2. i=1, spells[i]=1, l=5, pairs[1]=5-5=0.
3. i=2, spells[i]=3, l=2, pairs[2]=5-2=3.

Return [4,0,3].

### 5. Complexity.

**Time: O(mlogm+nlogm)** - Where n and m are the lengths of spells and potions respectively. Sorting potions takes O(mlogm) time. I also iterated through spells and for each spell I used binary search which takes O(logm) time.

**Space: O(n+m)** - I created a list pairs of size n. Sorting potions also takes O(m) extra space.

### 6. Edge cases.

- If none of the potions satisfy the condition, l will be equal to the length of potions so pairs[i] will be 0.

### 7. Attempts and mistakes.

On my first attempt, I created a variable g to determine whether I should search on the left or right side of the list. But then I realized I could simply compare the product of the middle element and the current spell with success at each iteration and update l or r accordingly.
