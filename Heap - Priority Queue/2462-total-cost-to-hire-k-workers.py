import heapq
class Solution(object):
    def totalCost(self, costs, k, candidates):
        """
        :type costs: List[int]
        :type k: int
        :type candidates: int
        :rtype: int
        """
        q=[]
        left=0
        right=len(costs)-1
        summ=0

        for i in range(candidates):
            if left<=right:
                heapq.heappush(q,[costs[left],left])
                left+=1

            if left<=right:
                heapq.heappush(q,[costs[right],right])
                right-=1

        for i in range(k):
            current=heapq.heappop(q)
            summ+=current[0]

            if left<=right:
                if current[1]<left:
                    heapq.heappush(q,[costs[left],left])
                    left+=1
                else:
                    heapq.heappush(q,[costs[right],right])
                    right-=1

        return summ
