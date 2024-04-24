class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits: return []

        D = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }

        L = len(digits)
        if L == 1:
            return D[digits]
        elif L == 2:
            return [x + y for x in D[digits[0]] for y in D[digits[1]]]
        elif L == 3:
            return [x + y + z for x in D[digits[0]] for y in D[digits[1]] for z in D[digits[2]]]
        elif L == 4:
            return [x + y + z + a for x in D[digits[0]] for y in D[digits[1]] for z in D[digits[2]] for a in D[digits[3]]]