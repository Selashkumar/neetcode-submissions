class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            if n in seen:
                return False 
            seen.add(n)
            numSum = 0
            while n:
                val = n % 10
                numSum += val * val
                n = n // 10
            n = numSum
        return True