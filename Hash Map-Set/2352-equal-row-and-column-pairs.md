# 2352. Equal Row and Column Pairs

**Medium · Hash Map/Set**

**Accepted code (language: Python 3)**

```python
class Solution(object):
    def equalPairs(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        dic = {}

        for i in range(len(grid)):
            l = []
            for j in range(len(grid[i])):
                l.append(grid[j][i])
            x = tuple(l)
            if x not in dic:
                dic[x] = 0
            dic[x] += 1

        count = 0

        for i in grid:
            x = tuple(i)
            if x in dic:
                count += dic[x]

        return count
```

## Proof

<img width="674" height="422" alt="image" src="https://github.com/user-attachments/assets/eab4b76b-0019-41e6-b466-d784eb15e4a0" />


### 1. Problem in my own words.

Given a matrix, return the number of pairs of rows and columns that are equal.

### 2. Key idea/pattern.

I iterated through the matrix and appended the column values. Then, I converted the columns into tuples and stored them as keys in a dictionary and their frequencies as values. Then, I iterated through the grid and checked if the current row exists in the dictionary. If so, I added its frequency to the count. This works because adding the frequency gives us the total number of equal row and column pairs.

### 3. Step-by-step approach.

1. Create an empty dictionary `dic`.
2. Iterate through the matrix.
3. Create an empty list `l`.
4. Iterate through the rows in the matrix, and append the element at the current index of each row to `l`.
5. Convert `l` to a tuple. `l` now represents one column.
6. Check if the tuple exists in the dictionary. If not, set its value to `0`.
7. Increment its value in `dic` by `1`.
8. Create a `count` integer variable and set it to `0`.
9. Iterate through the matrix and check if the rows converted into tuples exist in the dictionary. If so, increment `count` by their values.
10. Return `count`.

### 4. Walkthrough.

```python
grid = [[3,2,1],[1,7,6],[2,7,7]]
dic = {}
```

| i | l | dic |
|---|---|---|
| 0 | [3,1,2] | {(3,1,2):1} |
| 1 | [2,7,7] | {(3,1,2):1, (2,7,7):1} |
| 2 | [1,6,7] | {(3,1,2):1, (2,7,7):1, (1,6,7):1} |

**Count = 0**

| x | count |
|---|---|
| (3,2,1) | 0 |
| (1,7,6) | 0 |
| (2,7,7) | 1 |

**Return count**

### 5. Complexity.

**Time: O(n²)** - I iterated through each element in the matrix, which takes O(n²). Then I iterated through the rows of the matrix, which takes O(n). Dictionary lookups take O(1) and converting the rows and columns to tuples take O(n) each. The overall complexity becomes O(n²).

**Space: O(n²)** - I created a dictionary to store the columns, and each column contains n elements so the dictionary takes O(n²) space. and the temporary list takes O(n).

### 6. Edge cases.

- If there are duplicate columns or rows, the solution handles them by adding the corresponding column frequencies to count.
- A matrix containing only one element returns 1, since its only row and column are equal.

### 7. Attempts and mistakes.

On my first version, I created a transposed matrix. Then, I stored only the first elements of the column in the dictionary and a list containing the frequency and the index number, which made up the transpose matrix, as the value of the dictionary.

Then, i iterated through the matrix and if the first element of the current row existed in the dictionary, I compared the corresponding column from the transposed matrix with the full row. If they were equal, I incremented count by the frequency. This approach failed because storing only the first element was insufficient.
