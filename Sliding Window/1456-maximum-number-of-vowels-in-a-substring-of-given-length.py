class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        vowels={"a","e","i","o","u"}
        c=0
        for i in range(k):
            if s[i] in vowels:
                c+=1
        max_vowels=c
        for i in range(k,len(s)):
            if s[i] in vowels:
                c+=1
            if s[i-k] in vowels:
                c-=1
            if c>max_vowels:
                max_vowels=c
        return max_vowels
