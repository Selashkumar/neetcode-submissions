class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        val = 0
        for i in range(len(digits) -1, -1, -1):
            val += digits[i] * (10 ** (len(digits) -1 - i))
        res = []
        val += 1
        while val:
            res.append(val % 10)
            val = val // 10
        return res[::-1]