class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = [1], [1]

        for i in range(len(nums) - 1):
            prefix.append(
                prefix[i] * nums[i]
            )
        
        for j in range(len(nums) - 1, 0, -1):
            suffix.append(
                suffix[-1] * nums[j]
            )
        
        results = []
        for k in range(len(nums)):
            results.append(
                prefix[k] * suffix[len(nums) - 1 - k]
            )
        
        return results