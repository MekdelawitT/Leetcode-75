class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        dic={}
        def dp(i,nums):
            if i>=len(nums):
                return 0
            if i in dic:
                return dic[i]
            r=nums[i]+dp(i+2,nums)
            s=dp(i+1,nums)
            dic[i]=max(r,s)
            return dic[i]
        return dp(0,nums)
