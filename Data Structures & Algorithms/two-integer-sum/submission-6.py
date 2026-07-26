class     Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for i, a in enumerate(nums):
            x = target - a
            if x in nums:
                j = nums.index(x)
                if i != j:
                    return sorted([i, j])