class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        s=set()
    
        def dfs(i):
            if i in s:
                return
            s.add(i)
            for j in rooms[i]:
                dfs(j)


        dfs(0)
        return len(s)==len(rooms)
        
        
