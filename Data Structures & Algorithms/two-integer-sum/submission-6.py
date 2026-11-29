class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index = {}

        for idx, num in enumerate(nums):
            if target - num in index:
                return [index[target - num], idx]
            
            index[num] = idx
