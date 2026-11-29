class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write_idx = 0
        for iter_idx in range(len(nums)):
            if nums[iter_idx] != val:
                nums[write_idx] = nums[iter_idx]
                write_idx += 1
        
        return write_idx