from collections import deque
class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        s=set()
        q=deque()
        count=0
        x=len(grid[0])
        y=len(grid)

        for i in range(y):
            for j in range(x):
                if grid[i][j]==2:
                    q.append([i,j])
                elif grid[i][j]==1:
                    s.add((i,j))

        while q:
            if not s:
                return count

            for i in range(len(q)):
                current=q.popleft()

                if (current[0]-1,current[1]) in s:
                    s.remove((current[0]-1,current[1]))
                    q.append([current[0]-1,current[1]])

                if (current[0]+1,current[1]) in s:
                    s.remove((current[0]+1,current[1]))
                    q.append([current[0]+1,current[1]])

                if (current[0],current[1]-1) in s:
                    s.remove((current[0],current[1]-1))
                    q.append([current[0],current[1]-1])

                if (current[0],current[1]+1) in s:
                    s.remove((current[0],current[1]+1))
                    q.append([current[0],current[1]+1])

            count+=1

        if s:
            return -1
        return count
