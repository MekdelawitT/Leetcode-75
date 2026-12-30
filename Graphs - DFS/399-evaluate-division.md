# 399. Evaluate Division — Medium — Graphs - DFS

## Accepted code (language: Python)

```python
class Solution(object):
    def calcEquation(self, equations, values, queries):
        """
        :type equations: List[List[str]]
        :type values: List[float]
        :type queries: List[List[str]]
        :rtype: List[float]
        """
        dic={}
        for i in range(len(equations)):
            if equations[i][0] not in dic:
                dic[equations[i][0]]=[]
            if equations[i][1] not in dic:
                dic[equations[i][1]]=[]
            dic[equations[i][0]].append([equations[i][1],values[i]])
            dic[equations[i][1]].append([equations[i][0],(1/values[i])])

        ans=[]
        
        def dfs(x,y,summ):
            if x==y:
                return summ
            s.add(x)
            for i in range(len(dic[x])):
                if dic[x][i][0] not in s:
                    result=dfs(dic[x][i][0],y,summ*dic[x][i][1])
                    if result!=-1:
                        return result
            return -1.0

        for i in range(len(queries)):
            if queries[i][0] not in dic or queries[i][1] not in dic:
                ans.append(float(-1))
            else:
                s=set()
                summ=dfs(queries[i][0],queries[i][1],1.0)
                ans.append(summ)

        return ans
```

## Proof:

<img width="660" height="380" alt="image" src="https://github.com/user-attachments/assets/c06411f0-f88a-47a9-804e-a20441e1d65c" />


### 1. Problem in my own words.

Given a list of equations and their values, find the values of the equations given in queries. If a particular equation cannot be solved, return –1.0 for that one.

### 2. Key idea/pattern.

If i know the value of a/b and b/c then I can get the value of a/c by simply multiplying the two values. I can also get the value of b/a by dividing 1 by the value of a/b.

So I created a dictionary and for each equation the dividend is the key and the divisor and the value of the equation together are the values

Then I used a recursive function and starting from the first variable I kept on multiplying the values encountered until I reached the second variable and returned the value. I also used a set to store the variables I visited.

### 3. Step-by-step approach.

1. Create an empty dictionary dic.
2. Iterate through equations and for each variable if it doesn't exist in dic assign an empty list to it.
3. Append the second variable and its value as a list to dic[first variable] and do the same for the first variable but with 1 divided by the value.
4. Create an empty list ans.
5. Create a recursive function dfs that takes x,y and summ as parameters.
6. If x equals y return summ. Otherwise add x to the set.
7. Iterate through dic[x] and if the variable is not in the set call the function by giving the variable, y and summ multiplied by the value as parameters.
8. If the returned value is not equal to -1 return it. After the loop return -1.0.
9. Outside the function iterate through queries and if either of the variables doesn't exist in dic append -1.0 to ans.
10. Otherwise create an empty set and call the function by passing the two variables and 1.0 and append the returned value onto ans.
11. Return ans.

### 4. Walkthrough.

equations = [["a","b"],["b","c"]], values = [2.0,3.0], queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]

dic={"a":[["b",2.0]], "b":[["a",0.5],["c",3.0]], "c":[["b",1/3]]}

1. a/c, call dfs(a,c,1), dfs(b,c,2), dfs(c,c,6), append 6.0.
2. b/a, call dfs(b,a,1), dfs(a,a,0.5), append 0.5.
3. a/e, e doesn't exist in dic so append -1.0.
4. a/a, call dfs(a,a,1), since x==y append 1.0.
5. x/x, x doesn't exist in dic so append -1.0.

### 5. Complexity.

**Time: O(n+m*n)** - Where n and m are the lengths of equations and queries respectively. Setting up the dictionary takes O(n) time. I also iterated through queries and for each query I will go through each equation at worst.

**Space: O(n+m)** - I created a dictionary and a set which take O(n) space. I also used a recursive function which takes O(n) at worst and created a list ans of size m.

### 6. Edge cases.

- If the two variables are the same but don't exist in the dictionary, append -1.0.

### 7. Attempts and mistakes.

On my first attempt, I didn't consider the fact that since i stored both a/b and b/a in the dictionary, I would be calling the function for a then b then again for a and so on. So I used a set to store the variables I visited.
