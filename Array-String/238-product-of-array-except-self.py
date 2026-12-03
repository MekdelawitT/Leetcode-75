class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer=[1]
    
        for i in range(1,len(nums)):
            answer.append(answer[i-1]*nums[len(nums)-i])
           
        answer.reverse()
        prefix=1
        for i in range(1,len(nums)):
            answer[i]*=prefix*nums[i-1]
            prefix*=nums[i-1]
        return answer
        
