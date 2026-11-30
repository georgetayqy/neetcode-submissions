import heapq

# Heap Sort
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        heapq.heapify(nums)
        sorted_array = []

        while nums:
            sorted_array.append(
                heapq.heappop(nums)
            )
        
        return sorted_array