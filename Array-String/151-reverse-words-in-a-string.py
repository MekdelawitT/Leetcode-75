class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=[]
        i=0
        while i<len(s):
            if ord(s[i])!=32:
                start=i
                while i<len(s) and ord(s[i])!=32:
                    i+=1
                l.append(s[start:i])
            else:
                i+=1
        l. reverse()
        return " ".join(l)
            

      
