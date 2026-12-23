class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        y = set()
        for i in nums:
            if i in y:
                return True
            else:
                y.add(i)

        return False