class Solution(object):
    def countOdds(self, low, high):
        if not low % 2 == 0 and not high % 2 == 0:
            return ((high-low)/2 + 1)
        elif low % 2 == 0 and high % 2 == 0:
            return (((high - 1)-(low + 1))/2 + 1)
        elif low % 2 == 0 and not high % 2 == 0:
            return ((high-(low + 1))/2 + 1)
        elif not low % 2 == 0 and high % 2 == 0:
            return (((high - 1)-low)/2 + 1)