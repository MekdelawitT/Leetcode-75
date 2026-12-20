from collections import deque
class Solution(object):
    def predictPartyVictory(self, senate):
        """
        :type senate: str
        :rtype: str
        """
        dc={}
        for i in senate:
            if i not in dc:
                dc[i]=0
            dc[i]+=1
        
        if len(dc)==1:
            if "R" in dc:
                return  "Radiant"
            return "Dire" 
        q=deque(senate)
        
        delete={"R":0, "D":0}
        while q:
            if dc["R"]==0:
                return "Dire"
            elif dc["D"]==0:
                return "Radiant"
            if delete[q[0]]>0:
                dc[q[0]]-=1
                delete[q[0]]-=1
                q.popleft()
                continue
            
            if q[0]=="R":
                delete["D"]+=1 
            else:
                delete["R"]+=1
            q.append(q.popleft())       
        

