class Solution(object):
    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        potions.sort()
        pairs=[0]*len(spells)

        for i in range(len(spells)):
            l=0
            r=len(potions)

            while l<r:
                mid=(r+l)//2

                if potions[mid]*spells[i]>=success:
                    r=mid
                else:
                    l=mid+1

            pairs[i]=len(potions)-l

        return pairs
