class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        
        s=sum(nums[:k])
        max_value=s

        for i in range(k,len(nums)):
            s+=(nums[i]-nums[i-k])
            if s>max_value:
                max_value=s
       
        return max_value/float(k)

