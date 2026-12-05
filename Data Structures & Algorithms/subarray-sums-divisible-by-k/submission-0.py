class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        preSum = 0
        res = 0
        remainCount = defaultdict(int)
        remainCount[0] = 1
        for n in nums:
            preSum += n
            rem = preSum % k
            if rem in remainCount:
                res += remainCount[rem]
            remainCount[rem] += 1
        return res