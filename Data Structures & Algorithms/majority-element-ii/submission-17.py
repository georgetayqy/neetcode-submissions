class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        majority = {}

        for num in nums:
            if num in majority:
                majority[num] += 1
            else:
                if len(majority) < 2:
                    majority[num] = 1
                else:
                    for key in list(majority.keys()):
                        majority[key] -= 1
                    
                        if majority[key] == 0:
                            del majority[key]
        
        return [
            key for key in majority.keys()
            if nums.count(key) > (len(nums) // 3)
        ]