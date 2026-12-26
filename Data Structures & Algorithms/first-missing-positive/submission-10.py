class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # the first positive missing integer must come
        # from the range [1, k + 1]
        # for our case, we just need to make sure to sort [1, k]
        # into its slots (map <i>{1 to k} -> <idx>{0 to k-1})

        idx = 0

        while idx < len(nums):
            # if the number <i> is out of range, we skip it
            # to the next <idx>
            if nums[idx] <= 0 or nums[idx] > len(nums):
                idx += 1
                continue
            
            # we need to minus 1 as we want <i> -> <idx>
            swap_idx = nums[idx] - 1
            if nums[idx] == nums[swap_idx]:
                # if they are the same number (swapping 1 with 1)
                # we just skip forward
                idx += 1
                continue
            
            # otherwise, we swap them
            # we can skip checks and let the next loop iteration skip
            # in the event nums[idx] == idx + 1
            # !!! after the swap, nums[swap_idx] holds its correct value !!!
            # the value moved into nums[idx] is checked on the next iteration
            nums[idx], nums[swap_idx] = nums[swap_idx], nums[idx]

            # note: we have to keep swapping, until either we have exhausted
            # all number, or we swap into the right position
            # or we swap an invalid number in

        for idx, num in enumerate(nums):
            if num != (idx + 1):
                # any out of order number is the first missing number
                return idx + 1
        
        # if there are no out of order number, then the only number
        # left is k + 1
        return len(nums) + 1

            
