import heapq
class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        q=[]

        for i in range(len(nums)):
            heapq.heappush(q,-nums[i])

        for i in range(k):
            ans=heapq.heappop(q)

        return -ans
