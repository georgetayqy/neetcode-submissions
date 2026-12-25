from math import floor

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        majority = {}
        third = floor(len(nums) / 3)

        for num in nums:
            if num not in majority and len(majority) < 2:
                majority[num] = 1
            elif num not in majority and len(majority) >= 2:
                self.evict_and_admit(majority, num)
            elif num in majority:
                majority[num] += 1

        return [key for key in majority.keys() if nums.count(key) > third]
    
    def evict_and_admit(self, majority, admit):
        for key in list(majority.keys()):
            majority[key] -= 1

            if majority[key] == 0:
                majority.pop(key)
