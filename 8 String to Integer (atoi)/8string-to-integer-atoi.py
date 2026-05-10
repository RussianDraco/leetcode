class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.lstrip()

        if not s:
            return 0
        
        sign = -1 if s[0] == '-' else 1
        if s[0] in ['-', '+']:
            s = s[1:]
        
        if not s:
            return 0

        L = len(s)
        
        for i in range(L):
            if not s[i] == '0':
                break

        s = s[i:]

        if not s or not s[0].isnumeric():
            return 0
        if s.isnumeric():
            return max(min(sign * int(s), 2**31-1), -2**31)

        for i in range(L):
            if not s[i].isnumeric():
                break

        if i == 0:
            return 0
        
        return max(min(sign * int(s[0:i]), 2**31-1), -2**31)