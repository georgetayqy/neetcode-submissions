class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        length = len(nums)
        write_idx = 0

        while write_idx < length:
            if nums[write_idx] != val:
                write_idx += 1
            else:
                nums[write_idx] = nums[length - 1]
                length -= 1
        
        return length