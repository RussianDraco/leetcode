class Solution(object):
    def plusOne(self, digits):
        return [int(v) for v in str(int(''.join(map(str, digits))) + 1)]
