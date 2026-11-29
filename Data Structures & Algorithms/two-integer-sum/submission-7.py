class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index = {}

        for idx, num in enumerate(nums):
            if (complement := target - num) in index:
                return [index[complement], idx]
            
            index[num] = idx
