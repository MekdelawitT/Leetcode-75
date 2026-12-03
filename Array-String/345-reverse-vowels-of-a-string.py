class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        vowelSet={"a","e","i","o","u","A","E","I","O","U"}
        p=len(s)-1
        ans=""
        for i in range(len(s)):
            if s[i]in vowelSet:
                while s[p] not in vowelSet:
                    p-=1
                ans+=s[p]
                p-=1
            else:
                ans+=s[i]
        return ans
