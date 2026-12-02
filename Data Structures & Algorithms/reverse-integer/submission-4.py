class Solution:
    def reverse(self, x: int) -> int:
        minInt = -(2**31)
        maxInt = (2**31)-1
        res =0
        while x:
            digit = int(math.fmod(x, 10))
            x = int(x/10)
            if res > maxInt // 10 or (res == maxInt // 10 and digit > 7):
                return 0
            if res < int(minInt / 10) or (res == int(minInt / 10) and digit < -8):
                return 0
            res = (res*10) + digit
        return res