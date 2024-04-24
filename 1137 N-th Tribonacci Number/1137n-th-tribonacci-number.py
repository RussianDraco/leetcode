class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0: return 0
        if n == 1 or n == 2: return 1
        N = 2
        a = 0; b = 1; c = 1
        while N != n: c, b, a = a + b + c, c, b; N+=1
        return c