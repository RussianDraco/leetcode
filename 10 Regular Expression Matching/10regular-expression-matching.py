class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        if s == "":
            if p == "":
                return True
            
            if len(p) % 2 == 1:
                return False

            for x in range(len(p)//2):
                if p[x * 2 + 1] != '*':
                    return False
            
            return True

        if len(p) <= 1:
            if len(p) == 0:
                return False

            if p[0] == '.':
                return len(s) == 1
            else:
                return s == p

        if p[1] == '*':
            collapse = 2
            while collapse + 2 < len(p) and p[collapse+1] == '*' and p[collapse] == p[0]:
                collapse += 2
            
            if p[0] == '.':
                return any([self.isMatch(s[x:], p[collapse:]) for x in range(len(s)+1)])
            
            return any([self.isMatch(s[x:], p[collapse:]) for x in range(len(s) + 1) if s[:x] == p[0] * x])

        if p[0] == '.':
            if len(s) > 0:
                return self.isMatch(s[1:], p[1:])
            return False
        
        if p[0] == s[0]:
            return self.isMatch(s[1:], p[1:])
        else:
            return False