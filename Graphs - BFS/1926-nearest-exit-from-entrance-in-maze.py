from collections import deque
class Solution(object):
    def nearestExit(self, maze, entrance):
        """
        :type maze: List[List[str]]
        :type entrance: List[int]
        :rtype: int
        """
        x=len(maze[0])
        y=len(maze)
        s=set()
        s.add((entrance[0],entrance[1]))
        q=deque([entrance])
        count=0

        while q:
            for i in range(len(q)):
                current=q.popleft()

                if current!=entrance:
                    if current[0]==0 or current[0]==y-1 or current[1]==0 or current[1]==x-1:
                        return count

                if current[0]>0:
                    if maze[current[0]-1][current[1]]==".":
                        if (current[0]-1,current[1]) not in s:
                            s.add((current[0]-1,current[1]))
                            q.append([current[0]-1,current[1]])

                if current[0]<y-1:
                    if maze[current[0]+1][current[1]]==".":
                        if (current[0]+1,current[1]) not in s:
                            s.add((current[0]+1,current[1]))
                            q.append([current[0]+1,current[1]])

                if current[1]>0:
                    if maze[current[0]][current[1]-1]==".":
                        if (current[0],current[1]-1) not in s:
                            s.add((current[0],current[1]-1))
                            q.append([current[0],current[1]-1])

                if current[1]<x-1:
                    if maze[current[0]][current[1]+1]==".":
                        if (current[0],current[1]+1) not in s:
                            s.add((current[0],current[1]+1))
                            q.append([current[0],current[1]+1])

            count+=1

        return -1
