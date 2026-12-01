class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        MAX = 0x7FFFFFFF
        while b:
            temp = ((a & b) << 1) & mask
            a = (a ^ b) & mask
            b = temp
        return a if a <= MAX else ~(a ^ mask)