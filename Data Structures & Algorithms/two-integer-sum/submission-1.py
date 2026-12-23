class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sol = {}
        for i in range(len(nums)):
            comp = target - nums[i]
            if comp in sol:
                return [sol[comp], i]
            sol[nums[i]] = i