from collections import Counter

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        counter = Counter(nums)

        iterator = 0
        for number in [0, 1, 2]:
            for i in range(counter.get(number, 0)):
                nums[iterator] = number
                iterator += 1
