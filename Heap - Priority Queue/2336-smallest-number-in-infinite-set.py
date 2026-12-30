import heapq
class SmallestInfiniteSet(object):

    def __init__(self):
        self.current=1
        self.s=set()
        self.q=[]

    def popSmallest(self):
        """
        :rtype: int
        """
        if self.q:
            ans=heapq.heappop(self.q)
            self.s.add(ans)
            return ans

        ans=self.current
        self.s.add(ans)
        self.current+=1
        return ans

    def addBack(self, num):
        """
        :type num: int
        :rtype: None
        """
        if num in self.s:
            self.s.remove(num)
            heapq.heappush(self.q,num)
        

