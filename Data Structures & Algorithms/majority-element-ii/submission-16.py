class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        majority = [[None, 0], [None, 0]]

        for num in nums:
            if num == majority[0][0]:
                majority[0][1] += 1
            elif num == majority[1][0]:
                majority[1][1] += 1
            elif majority[0][0] is None:
                majority[0][0] = num
                majority[0][1] = 1
            elif majority[1][0] is None:
                majority[1][0] = num
                majority[1][1] = 1
            else:
                majority[0][1] -= 1
                majority[1][1] -= 1

                if majority[0][1] == 0:
                    majority[0][0] = None
                
                if majority[1][1] == 0:
                    majority[1][0] = None
        
        return [
            num for num in (majority[0][0], majority[1][0])
            if nums.count(num) > len(nums) // 3
        ]