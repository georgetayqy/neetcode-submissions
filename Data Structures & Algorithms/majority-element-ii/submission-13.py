from math import floor

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # for n/3 majority, there can at most be 3 - 1 = 2 of such elements
        majority = {}
        third = floor(len(nums) / 3)

        for num in nums:
            if num not in majority and len(majority) < 2:
                # if the number is not in the map, and there is space
                # admit it
                majority[num] = 1
            elif num not in majority and len(majority) >= 2:
                # if the number is not in the map, use it to reduce
                # the frequency count of ALL keys, not just the min
                # then discard this value -> do not admit it into map
                for key in list(majority.keys()):
                    majority[key] -= 1

                    if majority[key] == 0:
                        majority.pop(key)
            elif num in majority:
                # if num is seem before, increment count
                majority[num] += 1

        # then, loop over to check if they qualify as > n/3 count
        return [key for key in majority.keys() if nums.count(key) > third]
