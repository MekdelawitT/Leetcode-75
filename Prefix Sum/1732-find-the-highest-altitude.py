class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        maxx=0
        j=0
        for i in range(len(gain)):
            j+=gain[i]
            if j>maxx:
                maxx=j
        return maxx
