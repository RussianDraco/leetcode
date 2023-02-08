class Solution(object):
    def romanToInt(self, s):
        romans = ["I", "V", "X", "L", "C", "D", "M"]
        values = [1, 5, 10, 50, 100, 500, 1000]

        ss = []

        for s_ in list(s):
            ss.append(s_)

        ssl = len(ss)

        for x in range(ssl):
            try:
                if values[romans.index(ss[x])] < values[romans.index(ss[x + 1])]:
                    ss[x] = ss[x] + ss[x + 1]
                    ss.pop(x + 1)
            
            except IndexError:
                pass

        fin_sum = 0

        for s_ in ss:
            if len(list(s_)) == 1:
                fin_sum += values[romans.index(s_)]
            else:
                fin_sum += values[romans.index(list(s_)[1])] - values[romans.index(list(s_)[0])]
        
        return fin_sum
