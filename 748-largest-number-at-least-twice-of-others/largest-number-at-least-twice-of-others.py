class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        best = nums[0]
        best_i = 0
        for i in range(1,len(nums)):
            if nums[i]>best:
                best = nums[i]
                best_i = i
        for i in range(len(nums)):
            if i == best_i:
                continue
            if best<2*nums[i]:
                return -1
        return best_i
