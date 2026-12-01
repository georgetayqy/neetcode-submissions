class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero, two = 0, len(nums) - 1

        one = 0
        while one <= two:
            match nums[one]:
                case 1:
                    one += 1
                case 0:
                    nums[zero], nums[one] = nums[one], nums[zero]
                    # if zero, then we need to advance both zero and one, since we expand the starting segment of the list by 1
                    zero += 1
                    one += 1
                case 2:
                    nums[one], nums[two] = nums[two], nums[one]
                    two -= 1

