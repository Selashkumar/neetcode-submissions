class Solution:
    def countVowelPermutation(self, n: int) -> int:
        dp =[[], [1, 1, 1, 1, 1]]
        a, e, i, o, u = 0, 1, 2, 3, 4
        mod = 10**9 + 7
        for k in range(2, n +1):
            dp.append([0,0,0,0,0])
            dp[k][a] = (dp[k-1][e] + dp[k-1][i] + dp[k -1][u]) % mod
            dp[k][e] = (dp[k-1][a] + dp[k-1][i]) % mod
            dp[k][i] = (dp[k-1][e] + dp[k-1][o]) % mod
            dp[k][o] = dp[k-1][i]
            dp[k][u] = (dp[k-1][i] + dp[k-1][o]) % mod
        return sum(dp[n]) % mod
