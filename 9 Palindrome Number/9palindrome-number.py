class Solution(object):
    def isPalindrome(self, x):
        all_x = list(str(x))
        palin = ""
        l = len(all_x)
        n = 0
        for val in all_x:
            palin += all_x[l - n - 1]
            n+=1
        if palin == str(x):
            return True
        else:
            return False