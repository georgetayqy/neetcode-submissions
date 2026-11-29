class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        length = len(nums)
        right = len(nums) - 1

        for idx, num in enumerate(nums):
            if num != val:
                continue
            
            length -= 1
            while right >= 0 and nums[right] == val:
                right -= 1
            
            nums[idx] = nums[right]
            right -= 1
        
        return length
