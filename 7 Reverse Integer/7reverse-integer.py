class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        if x == 0: return 0
        s = str(x).replace("-", "")[::-1]

        while s[0] == "0":
            s = s[1:]

        s = int(s)

        tn = 2**31
        if -tn > s or tn < s:
            return 0
        elif x < 0:
            return -s
        else:
            return s