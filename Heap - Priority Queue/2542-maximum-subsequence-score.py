import heapq
class Solution(object):
    def maxScore(self, nums1, nums2, k):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type k: int
        :rtype: int
        """
        arr=[]
        q=[]
        summ=0
        maxx=0

        for i in range(len(nums1)):
            arr.append([nums2[i],nums1[i]])

        arr.sort(reverse=True)

        for i in range(len(arr)):
            heapq.heappush(q,arr[i][1])
            summ+=arr[i][1]

            if len(q)>k:
                summ-=heapq.heappop(q)

            if len(q)==k:
                maxx=max(maxx,summ*arr[i][0])

        return maxx
