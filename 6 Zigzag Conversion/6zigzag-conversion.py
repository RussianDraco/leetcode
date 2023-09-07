class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1: return s

        rows = [[] for x in range(numRows)]

        n = 0
        a = 1
        for c in list(s):
            rows[n].append(c)
            n+=a
            if n == numRows - 1: a = -1
            if n == 0: a = 1

        return ''.join([''.join(x) for x in rows])