class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        num_set = set(nums)
        longest = 1
        
        for num in num_set:
            if (num - 1) not in num_set:
                iterator = num
                current = 0

                while iterator in num_set:
                    current += 1
                    iterator += 1

                longest = max(longest, current)
        
        return longest
