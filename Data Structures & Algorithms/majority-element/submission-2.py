class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Boyer-Moore voting algo
        current = None
        count = 0

        for num in nums:
            if num != current:
                if count == 0:
                    current = num
                    count = 1
                else:
                    count -= 1
            else:
                count += 1
        
        return current
