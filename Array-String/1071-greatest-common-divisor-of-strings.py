class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        l1=len(str1)
        l2=len(str2)
        gcd=1
        for i in range(2,min(l1,l2)+1):
            if l1%i==0 and l2%i==0:
                gcd=i
        if str1[:gcd]!=str2[:gcd]:
            return ""
        s=str1[:gcd]
        if s*(len(str1)//gcd)==str1 and s*(len(str2)//gcd)==str2:
            return s
        return ""
