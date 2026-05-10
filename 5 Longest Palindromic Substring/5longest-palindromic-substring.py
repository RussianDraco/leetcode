class Solution:
    def longestPalindrome(self, s: str) -> str:
        L = len(s)

        if L <= 1:
            return s

        maxLen = 0
        palindrome = ""

        for i in range(L):
            for j in range(L-1, 0, -1):
                if j > i and s[i] == s[j]:
                    sublen = j - i + 1
                    if sublen > maxLen:
                        mirror = i + (sublen // 2)
                        if s[i:mirror + (sublen % 2)] == s[mirror:j + 1][::-1]:
                            maxLen = sublen
                            palindrome = s[i:j+1]

        return palindrome if palindrome else s[0]