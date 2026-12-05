class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        dp = [0] * (high + 1)
        for i in range(high, -1, -1):
            dp[i] = 1 if i >= low else 0
            if i + zero <= high:
                dp[i] += dp[i + zero]
            if i + one <= high:
                dp[i] += dp[i + one]
            dp[i] %= ((10**9) + 7) 
        return dp[0]