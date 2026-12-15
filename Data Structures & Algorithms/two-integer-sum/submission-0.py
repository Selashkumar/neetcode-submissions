class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        have = {}
        for i, n in enumerate(nums):
            if (target - n) in have:
                return [have[target - n], i]
            have[n] = i