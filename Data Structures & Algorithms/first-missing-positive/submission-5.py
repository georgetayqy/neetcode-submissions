class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # first missing positive integer can only come from
        # the range [1, k + 1]
        # do cyclic sort by putting the elements
        # into the [i - 1]th position
        # then iterate forward to find the first item out of order

        idx = 0

        while idx < len(nums):
            current_number_at_idx = nums[idx]

            # skip if the number is not in range [1, k]
            if (
                current_number_at_idx <= 0 
                or current_number_at_idx >= len(nums) + 1
            ):
                idx += 1
                continue
            
            # do the swap
            swap_idx = current_number_at_idx - 1
            number_at_current_number_idx = nums[swap_idx]
            if current_number_at_idx == number_at_current_number_idx:
                idx += 1
                continue
            else:
                nums[idx], nums[swap_idx] = nums[swap_idx], nums[idx]

                if nums[idx] == idx + 1:
                    idx += 1

        for idx, num in enumerate(nums):
            if num != (idx + 1):
                return idx + 1
        return len(nums) + 1