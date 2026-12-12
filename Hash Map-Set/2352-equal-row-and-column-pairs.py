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
            x=tuple(l)
            if x not in dic:
                dic[x] = 0
            dic[x]+=1
            
        count=0

        for i in grid:
            x=tuple(i)
            if x in dic:
                count+=dic[x]
                
        return count
