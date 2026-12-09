class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l=0
        r=0
        d=True
        count=0
        while r<len(nums):
            if nums[r]==0 and d:
                d=False
                r+=1
            elif nums[r]==0 and not d:
                if r-l>count:
                    count=r-l-1
                if nums[l]==0:
                    d=True
                l+=1
            else:
                r+=1
        if r-l>count:
            count=r-l-1
        return count
