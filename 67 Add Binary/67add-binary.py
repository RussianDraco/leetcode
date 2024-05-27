class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if a == "0" and b == "0":
            return "0"

        a = list(a)[::-1]
        b = list(b)[::-1]

        out = [0] * (max(len(a), len(b)) + 1)
        for x in range(max(len(a), len(b))):
            av = 0 if x > len(a) - 1 else int(a[x])
            bv = 0 if x > len(b) - 1 else int(b[x])

            s = av + bv
            if s == 1:
                out[x] += 1
            elif s == 2:
                out[x + 1] += 1

        for i in range(len(out) - 1):
            if out[i] >= 2:
                out[i] -= 2
                out[i + 1] += 1

        if out[-1] == 0:
            out.pop(-1)

        out.reverse()

        return(''.join([str(x) for x in out]))